# 740 Certified Quantum Error-Correcting Code Improvements Over `codetables.de` Across GF(2), GF(3), GF(4), and GF(5)

**Author:** Wayde Lyle (Independent, Isle of Man; ORCID `0009-0002-3379-4540`)  
**Baseline:** Live [`codetables.de`](https://www.codetables.de/) snapshot fetched 2026-12-29T17:31:22.739248+00:00 (verified by 24 live HTTP spot checks)

## 1. Overview and Scope

This report documents **740 certified stabilizer quantum error-correcting code improvements over live `codetables.de` lower bounds as of 2026-12-29** across `q = 2, 3, 4, 5` and exact quantum distances `d = 5..19`. Each record corresponds to a distinct `(q, n, k)` cell and supplies an explicit symplectic parity-check matrix `(H_x, H_z)`, an exact distance certificate, and a logical operator witness `w in S^perp \ S` of exact symplectic weight `d`.

The catalog makes no blanket claim of global literature priority for all 740 cells. We report two explicit prior-art comparison tiers per row in [`catalog/summary_740.csv`](../catalog/summary_740.csv):

1. **Four cited 2024-2026 preprints** (Girard; Marchesi Table 1; Li, Ling, Qiu, and Sun Table 5; Bag, Dinh, and Panario v3): **68 overlapping cells (27 direct)**, leaving **672 unmatched cells (280 direct)**.
2. **Wider late-2026 public repositories and preprints** (adding 113 further overlaps across Hashimoto's parent list and PGRS Theorems 3-4, Huibregtse, `nondoli11`, `omar7550`, VerifyHash, and Singh and Singh): **181 total overlapping cells (69 direct)**, leaving **at most 559 unmatched cells (238 direct)**. Because negative search results are provisional, 559 is a ceiling on candidates for priority rather than an exhaustive global priority certificate.

Under propagation dominance within this catalog, the 740 cells reduce to **313 mutually non-dominated masters** under subcode + ancilla propagation and **291 mutually non-dominated masters** under full propagation (subcode + ancilla + unconditional pure puncturing, per Ketkar et al. (2006) Lemmas 69-71 and Bag, Dinh, and Panario v3 Proposition 4.10).

| `q` | `codetables.de` cells | Direct | Propagated | Pure | Degenerate | Masters (S+A) | Masters (Full prop.) | 4-paper overlaps | Unmatched vs. 4 papers | Wider 2026 overlaps | Unmatched vs. wider 2026 (ceiling) | Exact `d` range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | 20 | 10 | 10 | 20 | 0 | 10 | 10 | 20 | 0 (0 direct) | 20 | 0 (0 direct) | 5 |
| 3 | 55 | 18 | 37 | 52 | 3 | 18 | 18 | 8 (`d = 6`) | 47 (14 direct) | 10 | 45 (13 direct) | 6..13 |
| 4 | 333 | 123 | 210 | 279 | 54 | 129 | 117 | 9 (`d = 6`) | 324 (117 direct) | 21 | 312 (109 direct) | 6..19 |
| 5 | 332 | 156 | 176 | 331 | 1 | 156 | 146 | 31 (`d = 7..9`) | 301 (149 direct) | 130 | 202 (116 direct) | 7..14 |
| **Total** | **740** | **307** | **433** | **682** | **58** | **313** | **291** | **68 (27 direct)** | **672 (280 direct)** | **181 (69 direct)** | **<= 559 (238 direct)** | **5..19** |

The 433 propagated records comprise 369 subcodes, 6 punctures, and 58 extensions by stabilized ancillas (classified by final operation; a subcode may descend from a punctured parent). Every record includes `pure`, `propagated`, `type`, `d_pure`, `d_quantum`, and `logical_witness` in `X` then `Z` order, where `d_pure` is the minimum weight of a nonzero normalizer element (including stabilizers).

737 cells improve the listed `codetables.de` lower bound by `+1`. Three quaternary cells improve it by `+2`, from `17` to `19`: `[[99,37,19]]_4` (direct), `[[99,36,19]]_4` (subcode), and `[[100,37,19]]_4` (ancilla extension). All 740 cells satisfy `lower < d <= upper` with zero duplicates and zero binary `d = 7` records (binary `d = 7, n = 252..255` codes near `k = 213..216` are published separately in [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255)).

![Four-panel diagnostic summary](../figures/track_b_qecc_records.png)

*Figure note (Panel C): the hatched `d = 7 excluded (schematic)` box indicates the untouched `n = 252..255` binary distance-7 regime purely schematically; actual `d = 7, n = 252..255` binary codes lie near `k = 213..216` and are published separately in [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255).*

## 2. Two-Tier Priority Disclosure (2024-2026 Preprints and Wider Public Repositories)

Every cell is tagged in [`catalog/summary_740.csv`](../catalog/summary_740.csv) with both Tier-1 (`unbeaten_2024_2026_preprints`, `preprint_overlap_note`) and Tier-2 (`unmatched_wider_2026_public`, `wider_public_overlap_note`) status. Under fixed `q`, a prior source code `[[N, K, D]]_q` covers `(n, k, d)` via Ketkar et al. Lemmas 69-71 / Bag et al. Proposition 4.10 when `s = max(0, N - n, k - K)` satisfies `D - s >= d` (requiring purity if `s > 0`).

### 2.1 Tier 1: Four Cited 2024-2026 Preprints (68 Covered, 672 Unmatched)

- **`q = 2` (20/20 covered; 0 unmatched):** Marin Girard (`arXiv:2611.08744`) constructs `[[245,220,5]]_2` through `[[251,226,5]]_2`, whose subcode and ancilla closure covers 18 of our 20 binary cells (`n = 245..253, k <= 226`). Marchesi (`hexagon:2612.01298v1`, Table 1) covers all 20 binary cells, explicitly supplying `[[252,227,5]]_2` and `[[253,228,5]]_2` (either of which implies `[[253,227,5]]_2`) in addition to covering `[[244,218,5]]_2`.
- **`q = 3` (8 covered; 47 unmatched):** Yang Li, San Ling, Runqing Qiu, and Zhonghua Sun (`arXiv:2612.33468`, 20 Dec 2026, Table 5) cover all 8 ternary `d = 6` cells (`n = 75..79`).
- **`q = 4` (9 covered; 324 unmatched):** Li, Ling, Qiu, and Sun (`arXiv:2612.33468`, Table 5) cover all 9 quaternary `d = 6` cells (`n = 54..60`).
- **`q = 5` (31 covered; 301 unmatched):** T. Bag, H. Q. Dinh, and D. Panario (`arXiv:2412.13613v3`, revised 20 Nov 2026) cover 31 quinary cells (`15` at `d = 7`, `4` at `d = 8`, `12` at `d = 9`) via explicit quasi-twisted codes and subcode/ancilla propagation.

### 2.2 Tier 2: Wider Late-2026 Public Repositories (+113 Overlaps; 181 Covered, <= 559 Unmatched)

Screening public Zenodo archives and GitHub code-table repositories available by 2026-12-29 identifies 113 further overlapping cells (42 direct), bringing total wider public-source overlaps to 181 (69 direct) and leaving at most 559 total (238 direct) unmatched:

- **`q = 3` (+2 -> 10 covered, <= 45 unmatched):** Both `d = 8` cells (`[[75,49,8]]_3`, `[[76,49,8]]_3`) are covered by `nondoli11` (`[[75,49,8]]_3`). All 4 `d = 7` cells and all 41 `d = 13` paired-site cells (`11` direct, `30` subcodes) remain unmatched.
- **`q = 4` (+12 -> 21 covered, <= 312 unmatched):** Hashimoto's parent list (`ramuza0113-sketch/qecc-codetables-2026`, 5 cells) and Huibregtse (`doi:10.5281/zenodo.25652526`, `treeboom/quaternary-qecc-lean4`, 7 cells) cover all 8 `d = 7` cells, both `d = 8` cells, `[[81,51,9]]_4`, and `[[58,26,10]]_4`. All three `+2` distance jumps `[[99,37,19]]_4`, `[[99,36,19]]_4`, and `[[100,37,19]]_4` remain unmatched.
- **`q = 5` (+99 -> 130 covered, <= 202 unmatched):**
  - **Hashimoto PGRS counterexample at `d = 12` (3 cells):** Hashimoto (`doi:10.5281/zenodo.24679949`, 30 Nov 2026, Theorems 3 and 4, p. 7) allows `q = 5, s = 3, n_0 = 26, (m_1, m_2, m_3) = (3, 5, 11)` (outside sum `14 <= 26`, avoiding the forbidden `25`, with the middle block on the full projective line `m_2 = q = 5`). Equation (14) yields `n = 78`, `k = 78 - 2(3 + 5 + 11) = 40`, and `d >= min(3*4, 2*6, 1*12) = 12`, covering `[[78,40,12]]_5` (direct), `[[78,39,12]]_5`, and `[[79,40,12]]_5`. Accordingly, 138 of the 141 quinary `d = 10..14` cells (including all 5 `d = 14` cells) remain unmatched, while the earlier blanket claim that every `d = 10..14` cell was unmatched is retracted.
  - **96 lower-distance (`d = 7..9`) overlaps:** Hashimoto's parent list (19), `nondoli11` (40), VerifyHash (34, including 4 via `s = 1` pure puncturing from pure parents in `doi:10.5281/zenodo.25496910`, `25500687`, and `25501547`), `omar7550` (2), and Singh and Singh (1, `[[76,55,7]]_5`, public by 27 Dec 2026). Without any new puncturing (`s = 0`), 177 of the 181 overlaps are already covered.
- **Strictly stronger prior bounds on 7 lower-distance cells:** Huibregtse supplies `[[55,35,8]]_4` (beating our `[[55,35,7]]_4` and `[[56,35,7]]_4`) and `[[55,38,7]]_4`, `[[56,39,7]]_4`, `[[57,40,7]]_4` (beating our `d = 6` codes at those three cells); VerifyHash (`doi:10.5281/zenodo.25452810`) supplies `[[83,61,8]]_5` (beating our `[[83,61,7]]_5` and `[[84,61,7]]_5`). Those 7 cells are explicitly flagged in `wider_public_overlap_note`; each shipped code's own exact quantum distance and dated `codetables.de` improvement remain verified.

## 3. Baseline and Independent Verification

The exact 740-cell baseline extract is archived in [`catalog/codetables_snapshot_740.json`](../catalog/codetables_snapshot_740.json), recording the 740 `(q, n, k)` lower and upper bounds from the 2026-12-29 UTC `codetables.de` snapshot (recording upstream snapshot digest `SHA-256: 6dac82f8125786b66ddb213e713ec6ca93a4e3abb7d94795fdf777c476184638`; only the 740-cell extract is packaged in this repository) together with 24 live HTTP spot checks across all four fields (`q = 2, 3, 4, 5`, querying table parameter `q^2`) confirming 100% agreement between the frozen extract and live pages.

The standalone verifier [`verification/verify_all_740.py`](../verification/verify_all_740.py) (paired with [`verification/verify_binary_cpp.cpp`](../verification/verify_binary_cpp.cpp)) uses explicit `ValueError` checks with zero bare `assert` statements (so all checks run identically under `python3 -O`) and verifies every record from first principles without external Python dependencies:

1. **Finite-field tower verification (`3/3`):** Proves irreducibility of each defining polynomial over the prime subfield by exhaustive monic-factor division up to half the degree (establishing that the quotient ring is a field), runs finite-field unit/inverse/commutativity/zero-divisor/primitive-generator sanity checks (`verify_axioms`), verifies `F < B < E` subfield embeddings, and exhaustively checks the symplectic-Hermitian equivalence across all `B x B` pairs.
2. **Symplectic orthogonality and exact rank (`740/740`):** Verifies `H_x H_z^T - H_z H_x^T = 0` over `GF(q)` and exact `GF(q)`-rank `n - k`.
3. **Nonbinary direct Hermitian orthogonality (`297/297`):** Verifies that every direct nonbinary stabilizer (`q = 3: 18`, `q = 4: 123`, `q = 5: 156`) is `GF(q^2)`-linear and satisfies literal Hermitian self-orthogonality `H (H^q)^T = 0` over `GF(q^2)`.
4. **Quaternary `GF(2)` trace-symplectic check (`333/333`):** Expands every `q = 4` matrix over `GF(2)` via `Tr_{GF(4)/GF(2)}` and verifies literal `GF(2)` trace-symplectic orthogonality and exact `GF(2)`-rank `2(n - k)`.
5. **Binary shape/bit checks and C++20 exhaustive syndrome injectivity (`20/20`):** Validates binary matrix dimensions, bit ranges, and distance metadata in Python, then enumerates all `1 + 3n + 9 C(n, 2)` error syndromes of weight `<= 2` (267,547 to 287,662 syndromes per code) in C++20 and verifies zero collisions, proving `d_pure >= 5`.
6. **Ternary paired-site independence (`1,750/1,750`):** Verifies at every paired evaluation point on `GF(81)` that the ratio `m_1 / m_2` of the two multipliers lies outside `GF(9)`.
7. **Logical witnesses (`740/740`):** Verifies exact symplectic weight `d`, commutation with every stabilizer generator, and linear independence outside the stabilizer rowspan (`rank + 1`).
8. **Propagated records and master-set audit (`433/433`):** Every one of the 433 propagated records (`369` subcodes, `6` punctures, `58` ancilla extensions) undergoes full independent output code recertification (Steps 2-7 above) plus parent-parameter/propagation-rule metadata checks (`s = parent_n - n >= 1` and `parent_d - s == d` for punctures, plus valid operation labels). Note that this check validates output codes and propagation metadata; it does not re-derive external parent matrices or linear transformations from scratch unless those parents are shipped. The verifier also recomputes the exact master sets (`313` subcode+ancilla; `291` full propagation under Ketkar et al. Lemmas 69-71 / Bag et al. Prop. 4.10).
9. **Per-row CSV consistency (`740/740`):** Joins every row of [`catalog/summary_740.csv`](../catalog/summary_740.csv) to its JSON record and snapshot entry, verifying exact agreement on `(q, n, k, d)`, `codetables_prev_d`, `gain`, construction operation type, master flags, overlap boolean/note consistency, monotonicity between Tier-1 and Tier-2 overlap flags, and aggregate counts (`672` vs. 4 cited papers; `559` vs. wider late-2026 public sources).
10. **Hostile negative controls (`10/10` rejected):** Confirms the verifier immediately rejects 10 adversarial mutations: (1) single-bit flip in `H_x`, (2) false `d + 1` claim, (3) dropped stabilizer row, (4) corrupted binary witness, (5) Euclidean instead of Hermitian inner product, (6) single-entry `GF(4)` corruption, (7) false `d = 20` claim on `[[99,37,19]]_4`, (8) `GF(9)`-dependent paired ternary multipliers, (9) dropped ancilla `Z`-row on `[[100,37,19]]_4`, and (10) multiplier-only mutation on `[[99,37,19]]_4` (changing only the first nonzero coordinate multiplier while leaving `H_x`, `H_z`, `points`, `infinity_scale`, and `logical_witness` intact, confirming rejection by the alternant moment-span check).

## 4. Field Conventions and Algebraic Distance Proof

This catalog builds on the nonbinary stabilizer and Hermitian alternant / subfield-subcode framework of Rains (1999), Bierbrauer and Edel (2000), Ketkar et al. (2006), Jin, Ling, Luo, and Xing (2010), and Jin and Xing (2014). Write `F = GF(q)`, `B = GF(q^2)`, and `E = GF(q^4)`, with basis `(1, u)` for `B/F` and basis `(1, v)` for `E/B`:

- **`q = 3` (`E = GF(81)`):** `GF(3)[t] / (t^4 + t^2 + 2)` in ascending base-3 digits, `F = {0, 1, 2}`, `u = 11`, `v = 3`, primitive generator `12`.
- **`q = 4` (`E = GF(256)`):** `GF(2)[t] / (t^8 + t^4 + t^3 + t^2 + 1)` (`0x11d`), `F` labels `(0, 1, 214, 215)`, `u = 78`, `v = 18`, primitive generator `2`.
- **`q = 5` (`E = GF(625)`):** `GF(5)[v] / (v^4 - 2)` with `u = v^2` and encoding `a + bu + cv + euv <-> a + 5b + 25c + 125e`, `F = {0, 1, 2, 3, 4}`, `u = 5`, `v = 25`, primitive generator `30`.

For each moment `i = 0, ..., d - 2`, split `m_j x_j^i in E` into its two `B`-components `(b_0, b_1)` in the basis `(1, v)`. For each component `b_tau`, split both `b_tau` and `u * b_tau` into `(X, Z)` coefficients over `F` in the basis `(1, u)`. The verifier confirms that every one of these `4(d - 1)` rows lies in the supplied stabilizer rowspan. When a projective infinity site is present, its coordinate is `0` for `i < d - 2` and `m_inf * inf_scale` (nonzero) at `i = d - 2`.

For an error `e_j = X_j + u Z_j in B`, commutation with a `B`-row and its `u`-multiple forces both the `u`-component of `x * e^q` and the `u`-component of `u * x * e^q` to vanish, which holds if and only if the full Hermitian product `x * e^q = 0` in `B`. Hence the `E`-valued moments `sum_j m_j x_j^i e_j^q` vanish for all `i = 0, ..., d - 2`. Grouping terms by distinct finite evaluation points `x` gives sums `c_x in E`:

- At an ordinary (multiplicity-1) finite site, `m_j != 0` so `e_j != 0` implies `c_x != 0`.
- At a paired ternary site (`q = 3`, multiplicity 2), `m_1 / m_2 not in GF(9)` guarantees that `m_1 e_1^3 + m_2 e_2^3 = 0` has only the trivial solution `e_1 = e_2 = 0` over `B = GF(9)`.

If the active error weight is strictly less than `d` and occupies `s` distinct finite points, the first `s <= d - 1` (or `s <= d - 2` when infinity is occupied) moment equations form a nonsingular square Vandermonde system on distinct points, forcing all finite errors to vanish. The final moment `i = d - 2` then forces any infinity error to vanish. This proves `d_pure >= d` on active sites. For ancilla-extended codes, each ancilla has its single-site `Z` operator in the stabilizer, so any commuting error has zero `X` there and its `Z` component can be cleared modulo the stabilizer; thus `d_pure = 1` while `d_quantum = d` is preserved (for example, `[[99,52,14]]_5` has `d_pure = 1` and `d_quantum = 14`, and the saved logical witness is zero on all ancillas).

For binary codes (`q = 2`), exhaustive C++20 enumeration checks strict injectivity of all `1 + 3n + 9 C(n, 2)` syndromes of weight `<= 2`. Any nonzero normalizer element of weight `<= 4` would split into two distinct errors of weight `<= 2` with identical syndromes, so zero collisions proves `d_pure >= 5`, and the weight-5 logical witness certifies exact equality `d = 5`.

## 5. Reported Construction Sweeps and Structural Limits

The construction search histories below summarize reported discovery provenance; the shipped replay verifier certifies each resulting output code directly rather than replaying the upstream search sweeps.

### 5.1 Quaternary (`q = 4`, 333 cells; 324 vs. 4 cited papers; <= 312 vs. wider 2026 repos)

The `S_64 = GF(16) + v GF(4)` family supplies 19 cells and the absolute trace-zero hyperplane `S_128` supplies 314 cells (including propagated variants); 75 records include a projective infinity site. Exact cell counts for `d = 6..19` are `9, 8, 2, 4, 56, 56, 62, 45, 17, 9, 2, 10, 17, 36`. Frobenius dependencies reduce full-support moment ranks below `4(d - 1)` to `16` at `d = 6` on `S_64`, and to `32, 60, 62` at `d = 10, 18, 19` on `S_128` (see [`catalog/ranks.txt`](../catalog/ranks.txt)).

Reported affine enumeration on `S_128` at `d = 19` yields nonzero weights `88, 96, 104, 120, 128`; adding the projective infinity point yields lengths `87, 91, 95, 99` below `101`, producing the direct `+2` distance jump `[[99,37,19]]_4` together with `[[99,36,19]]_4` and `[[100,37,19]]_4` (all three unmatched across both priority tiers). Pure puncturing from auxiliary supports (including two punctures of a length-102 support for length-100 `d = 16` codes) multiplies surviving moments by `prod (x - p)` over removed points `p`, with every resulting matrix and witness independently certified by `verify_all_740.py`.

### 5.2 Ternary (`q = 3`, 55 cells; 47 vs. 4 cited papers; <= 45 vs. wider 2026 repos)

Standard `GF(81)` scalar-weight supports yield 8 cells at `d = 6` (covered by Li et al.), 4 cells at `d = 7`, and 2 cells at `d = 8` (covered by `nondoli11`). Reported kernel sweeps on the 16-dimensional and 15-dimensional scalar kernels at `d = 11` and `d = 12` gave no winning lengths at their measured ranks, and rank screens on `GF(729) = GF(9)[v] / (v^3 - v - 1)` gave no winning lengths in the `n <= 100` range.

The **41 unmatched `d = 13` cells** at `n = 90..100` (`k = 42..52`, comprising 11 direct and 30 subcodes) arise from **paired-site matrix weights on `GF(81)`**. Each evaluation point `x in GF(81)` carries a two-dimensional Hermitian form over `GF(9)` spanned by four fixed directions over `GF(3)`. The joint Hermitian Gram equations give a 144-dimensional linear kernel in 324 scalar variables; forcing selected forms to zero and decomposing nonzero forms into one or two rank-one terms (using `GF(9)`-independent multiplier directions for rank-two terms) permits more than 81 physical qudits (`n = 90..100`) while preserving full Vandermonde distance `d = 13` using all 48 independent checks.

### 5.3 Quinary (`q = 5`, 332 cells; 301 vs. 4 cited papers; <= 202 vs. wider 2026 repos)

All 332 codes on `S_125 = GF(25) + v GF(5)` in `GF(625)` span `d = 7..14` with counts `79, 62, 50, 41, 21, 47, 27, 5`. Of the 141 cells at `d = 10..14`, 3 `d = 12` cells (`[[78,39,12]]_5`, `[[78,40,12]]_5`, `[[79,40,12]]_5`) are covered by Hashimoto's PGRS Theorems 3-4 specialization (`doi:10.5281/zenodo.24679949`), leaving 138 of 141 unmatched (including all 5 `d = 14` cells). Reported enumeration of the 12-dimensional `GF(5)` norm kernel at `d = 14` yields direct weights `98` and `100` (and no direct weights `96, 97, 99`), with `[[99,52,14]]_5` obtained as a degenerate ancilla extension of `[[98,52,14]]_5`. At `d = 15` and `d = 16`, measured ranks `50` and `54` give no `codetables.de` improvement through `n = 100`.

### 5.4 Binary (`q = 2`, 20 cells; 20/20 covered by 2026 preprints)

The 20 binary records span `n = 244..253` at `d = 5`, built from binary BCH moment checks with even-sum symplectic replacement pairs and subcode propagation. Reported XOR-convolution projection tests over 26-bit syndrome sets found no 1D projection preserving injectivity at neighboring lengths `240..243` or `254..256` with sufficiently few checks. As disclosed in Section 2, all 20 cells are covered by 2026 preprints: 18 by Girard (`arXiv:2611.08744`) and all 20 (including `[[244,218,5]]_2` and `[[253,227,5]]_2`) by Marchesi (`hexagon:2612.01298v1`, Table 1).

## 6. Reproducibility

```bash
shasum -a 256 -c SHA256SUMS
python3 -B -O verification/verify_all_740.py
```

To regenerate the four-panel summary figure (requires `matplotlib`, `numpy`, and `Pillow`):

```bash
python3 figures/generate_figure.py
```

## 7. References

1. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, [`codetables.de`](https://www.codetables.de/) (accessed 2026-12-29).
2. E. M. Rains, *Nonbinary quantum codes*, IEEE Trans. Inf. Theory 45(5), 1827-1832 (1999).
3. J. Bierbrauer and Y. Edel, *Quantum twisted codes*, Journal of Combinatorial Designs 8(3), 174-188 (2000).
4. A. Ketkar, A. Klappenecker, S. Kumar, and P. K. Sarvepalli, *Nonbinary stabilizer codes over finite fields*, IEEE Trans. Inf. Theory 52(11), 4892-4914 (2006); preprint `arXiv:quant-ph/0508070`, Section 15, Lemmas 69-71.
5. L. Jin, S. Ling, J. Luo, and C. Xing, *Application of classical Hermitian self-orthogonal MDS codes to quantum MDS codes*, IEEE Trans. Inf. Theory 56(9), 4735-4740 (2010).
6. L. Jin and C. Xing, *A construction of new quantum MDS codes*, IEEE Trans. Inf. Theory 60(5), 2921-2925 (2014), `arXiv:1311.3009`.
7. T. Bag, H. Q. Dinh, and D. Panario, *New Nonbinary Quantum Codes from Quasi-Twisted Codes with Scalar and Matrix Twists*, `arXiv:2412.13613v3` (revised 20 Nov 2026), Proposition 4.10 and `q = 5` tables.
8. M. Girard, *Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables*, `arXiv:2611.08744` (2026).
9. M. Marchesi, binary distance-5 stabilizer constructions, `hexagon:2612.01298v1`, Table 1 (2026).
10. Y. Li, S. Ling, R. Qiu, and Z. Sun, *Improved Quantum Stabilizer Codes From Bivariate Polynomials and Trace Maps*, `arXiv:2612.33468`, Table 5 (20 Dec 2026).
11. Wider late-2026 public repositories screened in Section 2.2: Hashimoto (`doi:10.5281/zenodo.24679949`, Theorems 3-4, 30 Nov 2026; GitHub `ramuza0113-sketch/qecc-codetables-2026`), Huibregtse (`doi:10.5281/zenodo.25652526`; GitHub `treeboom/quaternary-qecc-lean4`), `nondoli11` (GitHub `qutrit-code-records`, `quaternary-code-records`, `highq-quantum-code-records`), `omar7550` (GitHub `stabilizer-codetables-records`), VerifyHash (`doi:10.5281/zenodo.25452810`, `25496910`, `25500687`, `25501547`; GitHub `verifyhash/coding-theory-records` and `boolean-circuits`), and Singh and Singh (GitHub `Mehardeep-Singh-GG/codetables.de-`).
