#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

// Standalone C++20 binary quantum stabilizer code verifier.
// Reads binary instances from stdin:
//   T
//   For each instance:
//     name n k d r
//     r lines of H_x (n ints 0/1)
//     r lines of H_z (n ints 0/1)
//     1 line of logical witness (2n ints: X then Z)
// Checks:
//   1. Exact F_2 symplectic orthogonality H_x H_z^T + H_z H_x^T == 0 (mod 2)
//   2. Exact F_2 rank == n - k (with r <= 63 for 64-bit syndrome bitmask)
//   3. Exact exhaustive weight <= 2 syndrome injectivity: all 1 + 3n + 9*C(n,2)
//      syndromes distinct, proving no nonzero normalizer element has weight <= 4
//      and therefore d_pure >= 5
//   4. Logical witness commutes with H, increases F_2 rank by 1, and has
//      symplectic weight == d.

struct Instance {
    std::string name;
    int n = 0, k = 0, d = 0, r = 0;
    std::vector<std::vector<uint8_t>> Hx, Hz;
    std::vector<uint8_t> wx, wz;
};

int f2_rank(std::vector<std::vector<uint8_t>> mat) {
    if (mat.empty()) return 0;
    int rows = static_cast<int>(mat.size());
    int cols = static_cast<int>(mat[0].size());
    int rank = 0;
    for (int c = 0; c < cols && rank < rows; ++c) {
        int piv = -1;
        for (int r = rank; r < rows; ++r) {
            if (mat[r][c]) {
                piv = r;
                break;
            }
        }
        if (piv < 0) continue;
        std::swap(mat[rank], mat[piv]);
        for (int r = rank + 1; r < rows; ++r) {
            if (mat[r][c]) {
                for (int j = c; j < cols; ++j) {
                    mat[r][j] ^= mat[rank][j];
                }
            }
        }
        ++rank;
    }
    return rank;
}

bool verify_instance(const Instance& inst, std::string& reason, size_t& syn_count_out) {
    const int n = inst.n, k = inst.k, d = inst.d, r = inst.r;
    if (r > 63) {
        reason = "r > 63 not supported by 64-bit mask";
        return false;
    }

    // 1. Symplectic orthogonality over GF(2)
    for (int i = 0; i < r; ++i) {
        for (int j = i; j < r; ++j) {
            int ip = 0;
            for (int c = 0; c < n; ++c) {
                ip ^= (inst.Hx[i][c] & inst.Hz[j][c]) ^ (inst.Hz[i][c] & inst.Hx[j][c]);
            }
            if (ip != 0) {
                reason = "symplectic_orthogonality_failed at (" + std::to_string(i) + "," + std::to_string(j) + ")";
                return false;
            }
        }
    }

    // 2. Exact GF(2) rank == n - k
    std::vector<std::vector<uint8_t>> H(r, std::vector<uint8_t>(2 * n, 0));
    for (int i = 0; i < r; ++i) {
        for (int c = 0; c < n; ++c) {
            H[i][c] = inst.Hx[i][c];
            H[i][n + c] = inst.Hz[i][c];
        }
    }
    int rk = f2_rank(H);
    if (rk != n - k) {
        reason = "rank_mismatch: got " + std::to_string(rk) + ", expected " + std::to_string(n - k);
        return false;
    }

    // 3. Exhaustive weight <= 2 syndrome injectivity
    // Single-qubit error syndromes at site c:
    //   X_c: bit i = Hz[i][c]
    //   Z_c: bit i = Hx[i][c]
    //   Y_c: bit i = Hx[i][c] ^ Hz[i][c]
    std::vector<uint64_t> sx(n, 0), sz(n, 0), sy(n, 0);
    for (int c = 0; c < n; ++c) {
        uint64_t mx = 0, mz = 0;
        for (int i = 0; i < r; ++i) {
            if (inst.Hz[i][c]) mx |= (1ULL << i);
            if (inst.Hx[i][c]) mz |= (1ULL << i);
        }
        sx[c] = mx;
        sz[c] = mz;
        sy[c] = mx ^ mz;
    }

    size_t expected_total = 1ULL + 3ULL * static_cast<size_t>(n) +
                            9ULL * static_cast<size_t>(n) * static_cast<size_t>(n - 1) / 2ULL;
    std::vector<uint64_t> syns;
    syns.reserve(expected_total);
    syns.push_back(0ULL);
    for (int c = 0; c < n; ++c) {
        syns.push_back(sx[c]);
        syns.push_back(sz[c]);
        syns.push_back(sy[c]);
    }
    for (int i = 0; i < n; ++i) {
        uint64_t a0 = sx[i], a1 = sz[i], a2 = sy[i];
        for (int j = i + 1; j < n; ++j) {
            uint64_t b0 = sx[j], b1 = sz[j], b2 = sy[j];
            syns.push_back(a0 ^ b0);
            syns.push_back(a0 ^ b1);
            syns.push_back(a0 ^ b2);
            syns.push_back(a1 ^ b0);
            syns.push_back(a1 ^ b1);
            syns.push_back(a1 ^ b2);
            syns.push_back(a2 ^ b0);
            syns.push_back(a2 ^ b1);
            syns.push_back(a2 ^ b2);
        }
    }
    syn_count_out = syns.size();
    if (syns.size() != expected_total) {
        reason = "internal_count_error";
        return false;
    }
    std::sort(syns.begin(), syns.end());
    for (size_t idx = 1; idx < syns.size(); ++idx) {
        if (syns[idx] == syns[idx - 1]) {
            reason = "syndrome_collision_weight_le_2 (d_pure <= 4)";
            return false;
        }
    }
    if (d != 5) {
        reason = "d_claimed != 5 cannot be certified by weight<=2 injectivity alone";
        return false;
    }

    // 4. Logical witness check
    int wt = 0;
    for (int c = 0; c < n; ++c) {
        if (inst.wx[c] || inst.wz[c]) ++wt;
    }
    if (wt != d) {
        reason = "witness_weight_mismatch: got " + std::to_string(wt) + ", expected " + std::to_string(d);
        return false;
    }
    for (int i = 0; i < r; ++i) {
        int ip = 0;
        for (int c = 0; c < n; ++c) {
            ip ^= (inst.Hx[i][c] & inst.wz[c]) ^ (inst.Hz[i][c] & inst.wx[c]);
        }
        if (ip != 0) {
            reason = "witness_does_not_commute at row " + std::to_string(i);
            return false;
        }
    }
    std::vector<uint8_t> wrow(2 * n, 0);
    for (int c = 0; c < n; ++c) {
        wrow[c] = inst.wx[c];
        wrow[n + c] = inst.wz[c];
    }
    H.push_back(wrow);
    int rk2 = f2_rank(H);
    if (rk2 != rk + 1) {
        reason = "witness_in_stabilizer (rank did not increase)";
        return false;
    }

    reason = "OK";
    return true;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int T = 0;
    if (!(std::cin >> T)) return 1;
    int passed = 0;
    for (int t = 0; t < T; ++t) {
        Instance inst;
        std::cin >> inst.name >> inst.n >> inst.k >> inst.d >> inst.r;
        inst.Hx.assign(inst.r, std::vector<uint8_t>(inst.n));
        inst.Hz.assign(inst.r, std::vector<uint8_t>(inst.n));
        for (int i = 0; i < inst.r; ++i)
            for (int c = 0; c < inst.n; ++c) {
                int v;
                std::cin >> v;
                inst.Hx[i][c] = static_cast<uint8_t>(v);
            }
        for (int i = 0; i < inst.r; ++i)
            for (int c = 0; c < inst.n; ++c) {
                int v;
                std::cin >> v;
                inst.Hz[i][c] = static_cast<uint8_t>(v);
            }
        inst.wx.resize(inst.n);
        inst.wz.resize(inst.n);
        for (int c = 0; c < inst.n; ++c) {
            int v;
            std::cin >> v;
            inst.wx[c] = static_cast<uint8_t>(v);
        }
        for (int c = 0; c < inst.n; ++c) {
            int v;
            std::cin >> v;
            inst.wz[c] = static_cast<uint8_t>(v);
        }

        std::string reason;
        size_t syn_count = 0;
        bool ok = verify_instance(inst, reason, syn_count);
        std::cout << inst.name << "\t" << (ok ? "PASS" : "FAIL") << "\t"
                  << syn_count << "\t" << reason << "\n";
        if (ok) ++passed;
    }
    return (passed == T) ? 0 : 2;
}
