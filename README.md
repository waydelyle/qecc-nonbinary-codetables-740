# 740 Certified Quantum Error-Correcting Code Improvements Over Live `codetables.de` Across GF(2), GF(3), GF(4), and GF(5)

This repository provides **740 certified stabilizer quantum error-correcting code (QECC) improvements over live [`codetables.de`](https://www.codetables.de/) lower bounds as of 2026-12-29** across all four finite fields `q = 2, 3, 4, 5` and exact quantum distances `d = 5..19`, together with full explicit parity-check matrices, algebraic and logical witnesses, and a standalone from-first-principles verification suite.

Of the 740 `codetables.de` cell improvements, **673 cells (281 direct)** remain unbeaten across 2024-2026 arXiv and Hexagon preprints not yet ingested into `codetables.de` (with all 67 overlapping cells explicitly disclosed below and tagged per row in [`catalog/summary_740.csv`](catalog/summary_740.csv)). Across the full catalog, **313** codes are mutually non-dominated masters under subcode + ancilla propagation, and **291** codes are mutually non-dominated masters under full Ketkar et al. (2006) Theorem 6 propagation (subcode + ancilla + unconditional pure puncturing).

Highlights include:
- **Three `+2` distance jumps at `q = 4` (`d = 17 -> 19`)**: `[[99,37,19]]_4` (direct), `[[99,36,19]]_4` (subcode), and `[[100,37,19]]_4` (ancilla extension), all unbeaten across 2024-2026 preprints.
- **41 ternary `d = 13` paired-site codes on `GF(81)`** (`n = 90..100`, `k = 42..52`), built from 2D Hermitian matrix weights over `GF(9)` with `1,750/1,750` paired sites verified `GF(9)`-independent, all unbeaten across 2024-2026 preprints.
- **301 unbeaten quinary (`q = 5`) cells** on `S_125` in `GF(625)`, including all `d = 10..14` records.

Binary `d = 7` codes at `n = 252..255` are intentionally excluded from this repository and are published separately in [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255).

![Four-panel diagnostic summary of the 740 quantum stabilizer code improvements](figures/track_b_qecc_records.png)

*Figure note (Panel C): the hatched `d = 7 excluded (schematic)` box marks the untouched `n = 252..255` binary distance-7 regime purely schematically; actual `d = 7, n = 252..255` binary codes lie near `k = 213..216` and are published separately in [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255).*

## Summary by Field, Master Counts, and 2024-2026 Preprint Overlaps

| Field `q` | `codetables.de` cells | Direct | Propagated | Pure | Degenerate | Masters (subcode+ancilla) | Masters (full Ketkar Thm 6) | 2024-2026 preprint overlaps | Unbeaten cells | Exact `d` range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `q = 2` | 20 | 10 | 10 | 20 | 0 | 10 | 10 | 19 (possibly 20)* | 1* | 5 |
| `q = 3` | 55 | 18 | 37 | 52 | 3 | 18 | 18 | 8 (`d = 6`) | 47 | 6..13 |
| `q = 4` | 333 | 123 | 210 | 279 | 54 | 129 | 117 | 9 (`d = 6`) | 324 | 6..19 |
| `q = 5` | 332 | 156 | 176 | 331 | 1 | 156 | 146 | 31 (`d = 7..9`) | 301 | 7..14 |
| **Total** | **740** | **307** | **433** | **682** | **58** | **313** | **291** | **67** | **673 (281 direct)** | **5..19** |

### Explicit 2024-2026 Preprint Overlap Disclosure (67 Cells)

A `codetables.de` table gap alone does not establish priority over recent preprints not yet ingested into the table. Auditing our 740 cells against 2024-2026 arXiv and Hexagon preprints identifies 67 overlapping cells (26 direct):

1. **`q = 2` (19 confirmed, possibly 20/20 covered):** 18 of 20 cells (`n = 245..253`, `k <= 226`) are covered via subcode and ancilla propagation from Marin Girard (`arXiv:2611.08744`). `[[244,218,5]]_2` is covered by Marchesi (`hexagon:2612.01298v1`), and the sole remaining binary cell `[[253,227,5]]_2` is also likely covered by Marchesi (`hexagon:2612.01298v1`).
2. **`q = 3` (8 `d = 6` cells covered; 47 cells unbeaten):** All 8 `d = 6` cells (`n = 75..79`) are covered by Yang Li, San Ling, Runqing Qiu, and Zhonghua Sun (`arXiv:2612.33468`, 20 Dec 2026). All 47 remaining ternary cells (`d = 7, 8, 13`), including all 41 `d = 13` paired-site codes on `GF(81)`, are unbeaten.
3. **`q = 4` (9 `d = 6` cells covered; 324 cells unbeaten):** All 9 `d = 6` cells (`n = 54..60`) are covered by Li, Ling, Qiu, and Sun (`arXiv:2612.33468`). All 324 remaining quaternary cells (`d = 7..19`), including all three `+2` distance jumps `[[99,37,19]]_4`, `[[99,36,19]]_4`, and `[[100,37,19]]_4`, are unbeaten.
4. **`q = 5` (31 `d = 7..9` cells covered; 301 cells unbeaten):** 31 cells at `d = 7..9` are covered via subcode and ancilla propagation from T. Bag, H. Q. Dinh, and D. Panario (`arXiv:2412.13613`, Dec 2024). All 301 remaining quinary cells, including every `d = 10..14` code, are unbeaten.

### Mutually Non-Dominated Master Counts

The 433 propagated codes comprise 369 subcodes, 6 punctures, and 58 ancilla extensions (classified by final operation). To distinguish genuinely independent constructions from propagation descendants, we report both dominance notions explicitly:

- **313 mutually non-dominated masters** under subcode + ancilla dominance (`n_1 <= n_2`, `k_1 >= k_2`, `d_1 >= d_2`).
- **291 mutually non-dominated masters** under full Ketkar et al. (2006) Theorem 6 dominance (subcode + ancilla + unconditional pure puncturing `[[n, k, d]]_q -> [[n - s, k + s, >= d - s]]_q` for pure codes).

## Repository Layout

- [`records/`](records/): All 740 verified JSON code witnesses (`q{q}_n{n}_k{k}_d{d}.json`), containing exact `H_x`, `H_z`, `logical_witness`, evaluation points, multipliers, infinity scale, ancilla count, `pure`, `d_pure`, `d_quantum`, and `live_bounds`.
- [`catalog/summary_740.csv`](catalog/summary_740.csv): Structured CSV catalog of all 740 codes with `q, n, k, d, codetables_prev_d, gain, construction, master_subcode_ancilla, master_full_ketkar, unbeaten_2024_2026_preprints, preprint_overlap_note, witness_file`.
- [`catalog/codetables_snapshot_740.json`](catalog/codetables_snapshot_740.json): Frozen `codetables.de` bounds (2026-12-29 UTC) for all 740 cells, full snapshot SHA-256, and 24 archived live HTTP spot checks.
- [`catalog/ranks.txt`](catalog/ranks.txt): Measured `GF(q)` moment-matrix ranks across full evaluation supports (`F81`, `S64`, `S128`, `S256`, `S125`).
- [`verification/verify_all_740.py`](verification/verify_all_740.py) and [`verification/verify_binary_cpp.cpp`](verification/verify_binary_cpp.cpp): Standalone Python + C++20 verifier with zero external Python dependencies beyond the standard library.
- [`figures/track_b_qecc_records.png`](figures/track_b_qecc_records.png) and [`figures/generate_figure.py`](figures/generate_figure.py): Four-panel diagnostic figure and its reproducible generator script.
- [`paper/report.md`](paper/report.md): Complete technical report detailing finite-field towers, algebraic distance proofs, construction sweeps, and audit methodology.
- [`.zenodo.json`](.zenodo.json): Academic metadata for Zenodo archival.
- [`SHA256SUMS`](SHA256SUMS): SHA-256 checksums for all tracked repository files.

## Independent Verification

Requirements: Python 3.10+ and a C++20 compiler (`g++` or `clang++`). No third-party Python packages are required to run verification.

```bash
# 1. Verify file integrity
shasum -a 256 -c SHA256SUMS

# 2. Run the full first-principles verification suite (~35s on Apple Silicon)
python3 verification/verify_all_740.py
```

`verification/verify_all_740.py` compiles `verification/verify_binary_cpp.cpp` in a temporary directory and verifies:

| Check | Result |
|---|---|
| Unique `(q, n, k)` inventory & zero excluded binary `d = 7` records | `740/740` PASS |
| Finite-field towers `GF(81)`, `GF(256)`, `GF(625)` irreducibility, axioms, exhaustive symplectic-Hermitian equivalence | `3/3` PASS |
| Symplectic orthogonality & exact `GF(q)` rank `n - k` | `740/740` PASS |
| Nonbinary direct codes `GF(q^2)`-linear & literal Hermitian `H (H^q)^T = 0` | `297/297` PASS (`q=3: 18, q=4: 123, q=5: 156`) |
| Quaternary (`q = 4`) literal `GF(2)` trace-symplectic & `GF(2)`-rank `2(n - k)` | `333/333` PASS |
| Binary (`q = 2`) C++20 exhaustive `wt <= 2` syndrome injectivity (`0` collisions) | `20/20` PASS |
| Ternary (`q = 3`) paired-site multipliers `GF(9)`-independent | `1,750/1,750` PASS |
| Logical witnesses `w in S^perp \ S` of exact symplectic weight `d` | `740/740` PASS |
| Ketkar et al. (2006) Theorem 6 propagations validated | `433/433` PASS |
| `codetables.de` snapshot bounds (`lo < d <= hi`) & CSV consistency | `740/740` PASS (`737` `+1`, `3` `+2`) |
| Hostile negative controls (bit flip, `d+1` claim, dropped row, witness corruption, Euclidean vs Hermitian, dependent paired multipliers, dropped ancilla `Z`-row) | `9/9` REJECTED |

## Acknowledgments and References

- **Markus Grassl**, *Bounds on the minimum distance of linear codes and quantum codes*, [`codetables.de`](https://www.codetables.de/) (snapshot 2026-12-29).
- **A. Ketkar, A. Klappenecker, S. Kumar, and P. K. Sarvepalli** (2006), *Nonbinary stabilizer codes over finite fields*, IEEE Trans. Inf. Theory 52(11), 4892-4914 (Theorem 6 propagation rules).
- **J. Bierbrauer and Y. Edel**, **E. M. Rains**, and **L. Jin and C. Xing** for the Hermitian alternant and subfield-subcode algebraic framework.
- **Marin Girard** (`arXiv:2611.08744`), *Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables*.
- **Marchesi** (`hexagon:2612.01298v1`), binary distance-5 stabilizer constructions.
- **Yang Li, San Ling, Runqing Qiu, and Zhonghua Sun** (`arXiv:2612.33468`, 20 Dec 2026), *Improved Quantum Stabilizer Codes From Bivariate Polynomials and Trace Maps*.
- **T. Bag, H. Q. Dinh, and D. Panario** (`arXiv:2412.13613`, Dec 2024), *New Nonbinary Quantum Codes from Quasi-Twisted Codes with Scalar and Matrix Twists*.
- **Companion binary `d = 7` repository**: [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255).

## License

MIT License. Copyright (c) 2026 Wayde Lyle. See [`LICENSE`](LICENSE).
