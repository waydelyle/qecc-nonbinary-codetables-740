# 740 Certified Quantum Error-Correcting Code Improvements Over Live `codetables.de` Across GF(2), GF(3), GF(4), and GF(5)

This repository provides **740 certified stabilizer quantum error-correcting code (QECC) improvements over live [`codetables.de`](https://www.codetables.de/) lower bounds as of 2026-12-29** across all four finite fields `q = 2, 3, 4, 5` and exact quantum distances `d = 5..19`, together with full explicit parity-check matrices, algebraic and logical witnesses, and a standalone from-first-principles verification suite.

Because a `codetables.de` table gap does not by itself establish global literature priority over recent preprints and public code repositories not yet ingested into the table, we report two explicit overlap tiers per row in [`catalog/summary_740.csv`](catalog/summary_740.csv):

- **Against the 4 cited 2024-2026 preprints** (Girard; Marchesi Table 1; Li, Ling, Qiu, and Sun Table 5; Bag, Dinh, and Panario v3): **68 cells (27 direct)** overlap, leaving **672 unmatched cells (280 direct)** (updating `[[253,227,5]]_2` as covered by Marchesi Table 1 so all 20/20 binary cells are marked covered).
- **Against wider late-2026 public repositories and preprints** (adding **113 further overlaps** across Hashimoto's parent list and PGRS Theorems 3-4, Huibregtse, `nondoli11`, `omar7550`, VerifyHash, and Singh and Singh): **181 total cells (69 direct)** overlap, leaving **at most 559 cells (238 direct)** unmatched across wider late-2026 public sources. This 559 count is an upper bound on priority candidates rather than an exhaustive global priority proof, while all **740** cells remain certified improvements over live `codetables.de` as of 2026-12-29.

Across the full catalog, **313** codes are mutually non-dominated masters under subcode + ancilla propagation, and **291** codes are mutually non-dominated masters under full propagation (subcode + ancilla + unconditional pure puncturing, per Ketkar et al. (2006) Lemmas 69-71 and Bag, Dinh, and Panario v3 Proposition 4.10).

Highlights (all remaining completely unmatched in both the 4-cited-papers and wider late-2026 public comparisons):
- **Three `+2` distance jumps at `q = 4` (`d = 17 -> 19`)**: `[[99,37,19]]_4` (direct), `[[99,36,19]]_4` (subcode), and `[[100,37,19]]_4` (ancilla extension).
- **41 ternary `d = 13` paired-site codes on `GF(81)`** (`11` direct and `30` subcodes at `n = 90..100`, `k = 42..52`), built from 2D Hermitian matrix weights over `GF(9)` with `1,750/1,750` paired sites verified `GF(9)`-independent.
- **Quinary (`q = 5`) high-distance frontier on `S_125` in `GF(625)`**: **301** cells unmatched against the 4 cited preprints and **at most 202 (116 direct)** unmatched across wider late-2026 public sources, including **138 of 141 `d = 10..14` cells** (all 5 `d = 14` cells remain unmatched; 3 `d = 12` cells `[[78,39,12]]_5`, `[[78,40,12]]_5`, `[[79,40,12]]_5` are covered by Hashimoto's PGRS Theorems 3-4 specialization).

Binary `d = 7` codes at `n = 252..255` are intentionally excluded from this repository and are published separately in [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255).

![Four-panel diagnostic summary of the 740 quantum stabilizer code improvements](figures/track_b_qecc_records.png)

*Figure note (Panel C): the hatched `d = 7 excluded (schematic)` box marks the untouched `n = 252..255` binary distance-7 regime purely schematically; actual `d = 7, n = 252..255` binary codes lie near `k = 213..216` and are published separately in [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255).*

## Summary by Field, Master Counts, and Prior-Art Overlap Tiers

| Field `q` | `codetables.de` cells | Direct | Propagated | Pure | Degenerate | Masters (S+A) | Masters (Full prop.) | 4 cited papers overlaps | Unmatched vs. 4 papers | Wider 2026 overlaps | Unmatched vs. wider 2026 (ceiling) | Exact `d` range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `q = 2` | 20 | 10 | 10 | 20 | 0 | 10 | 10 | 20 | 0 (0 direct) | 20 | 0 (0 direct) | 5 |
| `q = 3` | 55 | 18 | 37 | 52 | 3 | 18 | 18 | 8 (`d = 6`) | 47 (14 direct) | 10 | 45 (13 direct) | 6..13 |
| `q = 4` | 333 | 123 | 210 | 279 | 54 | 129 | 117 | 9 (`d = 6`) | 324 (117 direct) | 21 | 312 (109 direct) | 6..19 |
| `q = 5` | 332 | 156 | 176 | 331 | 1 | 156 | 146 | 31 (`d = 7..9`) | 301 (149 direct) | 130 | 202 (116 direct) | 7..14 |
| **Total** | **740** | **307** | **433** | **682** | **58** | **313** | **291** | **68 (27 direct)** | **672 (280 direct)** | **181 (69 direct)** | **<= 559 (238 direct)** | **5..19** |

### Tier 1: Four Cited 2024-2026 Preprints (68 Overlapping Cells, 27 Direct)

1. **`q = 2` (20/20 covered; 0 unmatched):** 18 cells (`n = 245..253`, `k <= 226`) are covered via subcode and ancilla propagation from Marin Girard (`arXiv:2611.08744`). Marchesi (`hexagon:2612.01298v1`, Table 1) covers all 20 binary targets, including both `[[244,218,5]]_2` and `[[253,227,5]]_2` (from `[[252,227,5]]_2` or `[[253,228,5]]_2`).
2. **`q = 3` (8 `d = 6` cells covered; 47 unmatched):** All 8 `d = 6` cells (`n = 75..79`) are covered by Yang Li, San Ling, Runqing Qiu, and Zhonghua Sun (`arXiv:2612.33468`, 20 Dec 2026, Table 5).
3. **`q = 4` (9 `d = 6` cells covered; 324 unmatched):** All 9 `d = 6` cells (`n = 54..60`) are covered by Li, Ling, Qiu, and Sun (`arXiv:2612.33468`, Table 5).
4. **`q = 5` (31 `d = 7..9` cells covered; 301 unmatched):** 31 cells at `d = 7..9` (`15` at `d = 7`, `4` at `d = 8`, `12` at `d = 9`) are covered via explicit codes and subcode/ancilla propagation from T. Bag, H. Q. Dinh, and D. Panario (`arXiv:2412.13613v3`, revised 20 Nov 2026).

### Tier 2: Wider Late-2026 Public Repositories (+113 Overlaps; 181 Total, 69 Direct)

Auditing the remaining 672 cells against late-2026 public Zenodo and GitHub QECC repositories identifies **113 additional overlaps (42 direct)**, assigned by first covering source in [`catalog/summary_740.csv`](catalog/summary_740.csv) (`unmatched_wider_2026_public` and `wider_public_overlap_note`):

- **`q = 3` (+2 overlaps -> 10 covered, <= 45 unmatched):** Both `d = 8` cells (`[[75,49,8]]_3`, `[[76,49,8]]_3`) are covered by `nondoli11` (`[[75,49,8]]_3`). All 4 `d = 7` cells and all 41 `d = 13` paired-site cells remain unmatched.
- **`q = 4` (+12 overlaps -> 21 covered, <= 312 unmatched):** 5 cells via Hashimoto (`qecc-codetables-2026`) and 7 cells via Huibregtse (`doi:10.5281/zenodo.25652526`, `treeboom/quaternary-qecc-lean4`), covering all 8 `d = 7` cells, both `d = 8` cells, `[[81,51,9]]_4`, and `[[58,26,10]]_4`. All three `+2` distance jumps at `d = 19` remain completely unmatched.
- **`q = 5` (+99 overlaps -> 130 covered, <= 202 unmatched):**
  - **Hashimoto PGRS Theorems 3-4** (`doi:10.5281/zenodo.24679949`, 30 Nov 2026): taking `q = 5, s = 3, n_0 = 26, (m_1, m_2, m_3) = (3, 5, 11)` yields `[[78,40,12]]_5`, covering 3 `d = 12` cells (`[[78,39,12]]_5`, `[[78,40,12]]_5`, `[[79,40,12]]_5`). The remaining 138 of 141 `d = 10..14` cells, including all 5 `d = 14` cells, remain unmatched.
  - **96 lower-distance (`d = 7..9`) cells** across Hashimoto's parent list (19), `nondoli11` (40), VerifyHash (34, including 4 via single pure puncture `s = 1` from pure parents in `doi:10.5281/zenodo.25496910`, `25500687`, `25501547`), `omar7550` (2), and Singh and Singh (1, `[[76,55,7]]_5`).
- **7 lower-distance cells with strictly stronger prior public bounds:** 5 quaternary cells (`[[55,35,7]]_4`, `[[56,35,7]]_4`, `[[55,38,6]]_4`, `[[56,39,6]]_4`, `[[57,40,6]]_4`, strictly beaten by Huibregtse's `d = 8` and `d = 7` codes) and 2 quinary cells (`[[83,61,7]]_5`, `[[84,61,7]]_5`, strictly beaten by VerifyHash's `[[83,61,8]]_5`, `doi:10.5281/zenodo.25452810`). Each shipped record's own exact quantum distance and dated `codetables.de` gain still stand.

### Mutually Non-Dominated Master Counts

The 433 propagated codes comprise 369 subcodes, 6 punctures, and 58 ancilla extensions (classified by final operation). To distinguish non-dominated parameter sets from propagation descendants within this catalog, we report both dominance notions explicitly:

- **313 mutually non-dominated masters** under subcode + ancilla dominance (`n_1 <= n_2`, `k_1 >= k_2`, `d_1 >= d_2`).
- **291 mutually non-dominated masters** under full propagation dominance (subcode + ancilla + unconditional pure puncturing `[[n, k, d]]_q -> [[n - s, k + s, >= d - s]]_q` for pure codes, per Ketkar et al. (2006) Lemmas 69-71 and Bag, Dinh, and Panario v3 Proposition 4.10).

## Repository Layout

- [`records/`](records/): All 740 verified JSON code witnesses (`q{q}_n{n}_k{k}_d{d}.json`), containing exact `H_x`, `H_z`, `logical_witness`, evaluation points, multipliers, infinity scale, ancilla count, `pure`, `d_pure`, `d_quantum`, and `live_bounds`.
- [`catalog/summary_740.csv`](catalog/summary_740.csv): Structured CSV catalog of all 740 codes with `q, n, k, d, codetables_prev_d, gain, construction, master_subcode_ancilla, master_full_ketkar, unbeaten_2024_2026_preprints, preprint_overlap_note, unmatched_wider_2026_public, wider_public_overlap_note, witness_file`.
- [`catalog/codetables_snapshot_740.json`](catalog/codetables_snapshot_740.json): Frozen `codetables.de` bounds (2026-12-29 UTC) for all 740 cells, upstream full snapshot SHA-256 reference, and 24 archived live HTTP spot checks.
- [`catalog/ranks.txt`](catalog/ranks.txt): Measured `GF(q)` moment-matrix ranks across full evaluation supports (`F81`, `S64`, `S128`, `S256`, `S125`).
- [`verification/verify_all_740.py`](verification/verify_all_740.py) and [`verification/verify_binary_cpp.cpp`](verification/verify_binary_cpp.cpp): Standalone Python + C++20 verifier with zero external Python dependencies beyond the standard library and zero bare `assert` statements (safe under `python3 -O`).
- [`figures/track_b_qecc_records.png`](figures/track_b_qecc_records.png) and [`figures/generate_figure.py`](figures/generate_figure.py): Four-panel diagnostic figure and its reproducible generator script.
- [`paper/report.md`](paper/report.md): Complete technical report detailing finite-field towers, algebraic distance proofs, construction sweeps, and audit methodology.
- [`.zenodo.json`](.zenodo.json): Academic metadata for Zenodo archival.
- [`SHA256SUMS`](SHA256SUMS): SHA-256 checksums for all tracked repository files.

## Independent Verification

Requirements: Python 3.10+ and a C++20 compiler (`g++` or `clang++`). No third-party Python packages are required to run verification.

```bash
# 1. Verify file integrity
shasum -a 256 -c SHA256SUMS

# 2. Run the full first-principles verification suite (also safe with -O)
python3 -B -O verification/verify_all_740.py
```

`verification/verify_all_740.py` compiles `verification/verify_binary_cpp.cpp` in a temporary directory and verifies:

| Check | Result |
|---|---|
| Unique `(q, n, k)` inventory & zero excluded binary `d = 7` records | `740/740` PASS |
| Finite-field towers `GF(81)`, `GF(256)`, `GF(625)`: defining-polynomial irreducibility, field-axiom sanity checks, subfield embeddings, and exhaustive symplectic-Hermitian equivalence | `3/3` PASS |
| Symplectic orthogonality & exact `GF(q)` rank `n - k` | `740/740` PASS |
| Nonbinary direct codes `GF(q^2)`-linear & literal Hermitian `H (H^q)^T = 0` | `297/297` PASS (`q=3: 18, q=4: 123, q=5: 156`) |
| Quaternary (`q = 4`) literal `GF(2)` trace-symplectic & `GF(2)`-rank `2(n - k)` | `333/333` PASS |
| Binary (`q = 2`) input shape/bit validation + C++20 exhaustive `wt <= 2` syndrome injectivity (`0` collisions) | `20/20` PASS |
| Ternary (`q = 3`) paired-site multipliers `GF(9)`-independent | `1,750/1,750` PASS |
| Logical witnesses `w in S^perp \ S` of exact symplectic weight `d` | `740/740` PASS |
| Propagated records: independent output code recertification + parent-parameter/propagation-rule metadata checks (Ketkar et al. Lemmas 69-71 / Bag et al. Prop. 4.10; does not re-derive external parent codes from scratch) | `433/433` PASS |
| `codetables.de` snapshot bounds (`lo < d <= hi`) & per-row `summary_740.csv` consistency (parameters, gains, masters, overlap flags/notes) | `740/740` PASS (`737` `+1`, `3` `+2`) |
| Hostile negative controls (bit flip, `d+1` claim, dropped row, witness corruption, Euclidean vs Hermitian, `GF(4)` entry corruption, `d=20` claim, dependent paired multipliers, dropped ancilla `Z`-row, multiplier-only mutation) | `10/10` REJECTED |

## Acknowledgments and References

- **Markus Grassl**, *Bounds on the minimum distance of linear codes and quantum codes*, [`codetables.de`](https://www.codetables.de/) (snapshot 2026-12-29).
- **A. Ketkar, A. Klappenecker, S. Kumar, and P. K. Sarvepalli** (2006), *Nonbinary stabilizer codes over finite fields*, IEEE Trans. Inf. Theory 52(11), 4892-4914 (`arXiv:quant-ph/0508070`, Section 15, Lemmas 69-71 for lengthening, pure puncturing, and dimension reduction).
- **E. M. Rains** (1999), *Nonbinary quantum codes*, IEEE Trans. Inf. Theory 45(5), 1827-1832.
- **J. Bierbrauer and Y. Edel** (2000), *Quantum twisted codes*, Journal of Combinatorial Designs 8(3), 174-188.
- **L. Jin, S. Ling, J. Luo, and C. Xing** (2010), *Application of classical Hermitian self-orthogonal MDS codes to quantum MDS codes*, IEEE Trans. Inf. Theory 56(9), 4735-4740; and **L. Jin and C. Xing** (2014), *A construction of new quantum MDS codes*, IEEE Trans. Inf. Theory 60(5), 2921-2925 (`arXiv:1311.3009`).
- **T. Bag, H. Q. Dinh, and D. Panario** (`arXiv:2412.13613v3`, revised 20 Nov 2026), *New Nonbinary Quantum Codes from Quasi-Twisted Codes with Scalar and Matrix Twists* (Proposition 4.10 propagation rules; explicit `q = 5` tables covering 31 cells at `d = 7..9`).
- **Marin Girard** (`arXiv:2611.08744`), *Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables*.
- **M. Marchesi** (`hexagon:2612.01298v1`, Table 1), binary distance-5 stabilizer constructions.
- **Yang Li, San Ling, Runqing Qiu, and Zhonghua Sun** (`arXiv:2612.33468`, 20 Dec 2026, Table 5), *Improved Quantum Stabilizer Codes From Bivariate Polynomials and Trace Maps*.
- **Wider late-2026 public QECC repositories screened in Tier 2:** Hashimoto (`doi:10.5281/zenodo.24679949`, 30 Nov 2026, Theorems 3-4 PGRS construction; GitHub `ramuza0113-sketch/qecc-codetables-2026`), Huibregtse (`doi:10.5281/zenodo.25652526`; GitHub `treeboom/quaternary-qecc-lean4`), `nondoli11` (GitHub `qutrit-code-records`, `quaternary-code-records`, `highq-quantum-code-records`), `omar7550` (GitHub `stabilizer-codetables-records`), VerifyHash (`doi:10.5281/zenodo.25452810`, `25496910`, `25500687`, `25501547`; GitHub `verifyhash/coding-theory-records` and `boolean-circuits`), and Singh and Singh (GitHub `Mehardeep-Singh-GG/codetables.de-`).
- **Companion binary `d = 7` repository**: [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255).

## License

MIT License. Copyright (c) 2026 Wayde Lyle. See [`LICENSE`](LICENSE).
