# 740 Certified Quantum Error-Correcting Code Improvements Over `codetables.de` Across GF(2), GF(3), GF(4), and GF(5)

**Author:** Wayde Lyle (Independent, Isle of Man)  
**Baseline:** Live [`codetables.de`](https://www.codetables.de/) snapshot fetched 2026-12-29T17:31:22.739248+00:00 (verified by 24 live HTTP spot checks)

## 1. Overview and Scope

This report documents **740 certified stabilizer quantum error-correcting code improvements over live `codetables.de` lower bounds as of 2026-12-29** across `q = 2, 3, 4, 5` and exact quantum distances `d = 5..19`. Each record corresponds to a distinct `(q, n, k)` cell and supplies an explicit symplectic parity-check matrix `(H_x, H_z)`, an exact distance proof, and a logical operator witness `w in S^perp \ S` of exact symplectic weight `d`.

The catalog makes no blanket claim of global literature priority for all 740 cells. Cross-checking against 2024-2026 arXiv and Hexagon preprints not yet ingested into `codetables.de` identifies **67 overlapping cells** (26 direct), leaving **673 unbeaten cells (281 direct)** across the four fields. Under propagation dominance, the 740 cells reduce to **313 mutually non-dominated masters** under subcode + ancilla propagation and **291 mutually non-dominated masters** under full Ketkar et al. (2006) Theorem 6 propagation (subcode + ancilla + unconditional pure puncturing).

| `q` | `codetables.de` cells | Direct | Propagated | Pure | Degenerate | Masters (S+A) | Masters (Ketkar Thm 6) | Preprint overlaps | Unbeaten cells | Exact `d` range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | 20 | 10 | 10 | 20 | 0 | 10 | 10 | 19 (possibly 20)* | 1* | 5 |
| 3 | 55 | 18 | 37 | 52 | 3 | 18 | 18 | 8 (`d = 6`) | 47 | 6..13 |
| 4 | 333 | 123 | 210 | 279 | 54 | 129 | 117 | 9 (`d = 6`) | 324 | 6..19 |
| 5 | 332 | 156 | 176 | 331 | 1 | 156 | 146 | 31 (`d = 7..9`) | 301 | 7..14 |
| **Total** | **740** | **307** | **433** | **682** | **58** | **313** | **291** | **67** | **673 (281 direct)** | **5..19** |

The 433 propagated records comprise 369 subcodes, 6 punctures, and 58 extensions by stabilized ancillas (classified by final operation; a subcode may descend from a punctured parent). Every record includes `pure`, `propagated`, `type`, `d_pure`, `d_quantum`, and `logical_witness` in `X` then `Z` order, where `d_pure` is the minimum weight of a nonzero normalizer element (including stabilizers).

737 cells improve the listed `codetables.de` lower bound by `+1`. Three quaternary cells improve it by `+2`, from `17` to `19`: `[[99,37,19]]_4` (direct), `[[99,36,19]]_4` (subcode), and `[[100,37,19]]_4` (ancilla extension). All 740 cells satisfy `lower < d <= upper` with zero duplicates and zero binary `d = 7` records (binary `d = 7, n = 252..255` codes near `k = 213..216` are published separately in [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255)).

![Four-panel diagnostic summary](../figures/track_b_qecc_records.png)

*Figure note (Panel C): the hatched `d = 7 excluded (schematic)` box indicates the untouched `n = 252..255` binary distance-7 regime purely schematically; actual `d = 7, n = 252..255` binary codes lie near `k = 213..216` and are published separately in [`waydelyle/qecc-stabilizer-records-255`](https://github.com/waydelyle/qecc-stabilizer-records-255).*

## 2. Priority Disclosure Against 2024-2026 Preprints

Every cell is tagged with `unbeaten_2024_2026_preprints` and `preprint_overlap_note` in [`catalog/summary_740.csv`](../catalog/summary_740.csv):

- **`q = 2` (19 confirmed, possibly 20/20 covered):** Marin Girard (`arXiv:2611.08744`) constructs `[[245,220,5]]_2` through `[[251,226,5]]_2`, whose subcode and ancilla closure covers 18 of our 20 binary cells (`n = 245..253, k <= 226`). Marchesi (`hexagon:2612.01298v1`) covers `[[244,218,5]]_2` and likely also `[[253,227,5]]_2`.
- **`q = 3` (8 covered; 47 unbeaten):** Yang Li, San Ling, Runqing Qiu, and Zhonghua Sun (`arXiv:2612.33468`, 20 Dec 2026) cover all 8 ternary `d = 6` cells (`n = 75..79`). All 47 remaining ternary cells (`4` at `d = 7`, `2` at `d = 8`, and all `41` paired-site codes at `d = 13`) remain unbeaten.
- **`q = 4` (9 covered; 324 unbeaten):** Li, Ling, Qiu, and Sun (`arXiv:2612.33468`) cover all 9 quaternary `d = 6` cells (`n = 54..60`). All 324 remaining quaternary cells (`d = 7..19`), including all three `+2` distance jumps at `d = 19`, remain unbeaten.
- **`q = 5` (31 covered; 301 unbeaten):** T. Bag, H. Q. Dinh, and D. Panario (`arXiv:2412.13613`, Dec 2024) cover 31 quinary cells at `d = 7..9` via their explicit quasi-twisted codes and subcode+ancilla propagation. All 301 remaining quinary cells, including every code at `d = 10..14`, remain unbeaten.

## 3. Baseline and Independent Verification

The exact baseline is archived in [`catalog/codetables_snapshot_740.json`](../catalog/codetables_snapshot_740.json), containing the 740 `(q, n, k)` lower and upper bounds from the 2026-12-29 UTC `codetables.de` snapshot (`SHA-256: 6dac82f8125786b66ddb213e713ec6ca93a4e3abb7d94795fdf777c476184638`) together with 24 live HTTP spot checks across all four fields (`q = 2, 3, 4, 5`, querying table parameter `q^2`) confirming 100% agreement between the frozen snapshot and live pages.

The standalone verifier [`verification/verify_all_740.py`](../verification/verify_all_740.py) (paired with [`verification/verify_binary_cpp.cpp`](../verification/verify_binary_cpp.cpp)) checks every record from first principles without external dependencies:

1. **Finite-field tower axioms (`3/3`):** Explicitly proves irreducibility of each defining polynomial over the prime subfield by exhaustive monic-factor division up to half the degree, verifies full field axioms and primitive generators, verifies `F < B < E` subfield embeddings, and exhaustively checks the symplectic-Hermitian equivalence across all `B x B` pairs.
2. **Symplectic orthogonality and exact rank (`740/740`):** Verifies `H_x H_z^T - H_z H_x^T = 0` over `GF(q)` and exact `GF(q)`-rank `n - k`.
3. **Nonbinary direct Hermitian orthogonality (`297/297`):** Verifies that every direct nonbinary stabilizer (`q = 3: 18`, `q = 4: 123`, `q = 5: 156`) is `GF(q^2)`-linear and satisfies literal Hermitian self-orthogonality `H (H^q)^T = 0` over `GF(q^2)`.
4. **Quaternary `GF(2)` trace-symplectic check (`333/333`):** Expands every `q = 4` matrix over `GF(2)` via `Tr_{GF(4)/GF(2)}` and verifies literal `GF(2)` trace-symplectic orthogonality and exact `GF(2)`-rank `2(n - k)`.
5. **Binary C++20 exhaustive syndrome injectivity (`20/20`):** Enumerates all `1 + 3n + 9 C(n, 2)` error syndromes of weight `<= 2` (267,547 to 287,662 syndromes per code) and verifies zero collisions, proving `d_pure >= 5`.
6. **Ternary paired-site independence (`1,750/1,750`):** Verifies at every paired evaluation point on `GF(81)` that the ratio `m_1 / m_2` of the two multipliers lies outside `GF(9)`.
7. **Logical witnesses (`740/740`):** Verifies exact symplectic weight `d`, commutation with every stabilizer generator, and linear independence outside the stabilizer rowspan (`rank + 1`).
8. **Propagation and master-set audit (`433/433`):** Validates all 433 Ketkar et al. (2006) Theorem 6 propagations and confirms the exact master counts (`313` subcode+ancilla; `291` full Ketkar Theorem 6).
9. **Hostile negative controls (`9/9` rejected):** Confirms the verifier immediately rejects 9 adversarial mutations (single-bit flip in `H_x`, false `d + 1` claim, dropped stabilizer row, corrupted witness, Euclidean instead of Hermitian inner product, single-entry `GF(4)` corruption, false `d = 20` claim on `[[99,37,19]]_4`, `GF(9)`-dependent paired ternary multipliers, and dropped ancilla `Z`-row).

## 4. Field Conventions and Algebraic Distance Proof

This catalog follows the Hermitian alternant and subfield-subcode lineage of Bierbrauer-Edel, Rains, and Jin-Xing. Write `F = GF(q)`, `B = GF(q^2)`, and `E = GF(q^4)`, with basis `(1, u)` for `B/F` and basis `(1, v)` for `E/B`:

- **`q = 3` (`E = GF(81)`):** `GF(3)[t] / (t^4 + t^2 + 2)` in ascending base-3 digits, `F = {0, 1, 2}`, `u = 11`, `v = 3`, primitive generator `12`.
- **`q = 4` (`E = GF(256)`):** `GF(2)[t] / (t^8 + t^4 + t^3 + t^2 + 1)` (`0x11d`), `F` labels `(0, 1, 214, 215)`, `u = 78`, `v = 18`, primitive generator `2`.
- **`q = 5` (`E = GF(625)`):** `GF(5)[v] / (v^4 - 2)` with `u = v^2` and encoding `a + bu + cv + euv <-> a + 5b + 25c + 125e`, `F = {0, 1, 2, 3, 4}`, `u = 5`, `v = 25`, primitive generator `30`.

For each moment `i = 0, ..., d - 2`, split `m_j x_j^i in E` into its two `B`-components `(b_0, b_1)` in the basis `(1, v)`. For each component `b_tau`, split both `b_tau` and `u * b_tau` into `(X, Z)` coefficients over `F` in the basis `(1, u)`. The verifier confirms that every one of these `4(d - 1)` rows lies in the supplied stabilizer rowspan. When a projective infinity site is present, its coordinate is `0` for `i < d - 2` and `m_inf * inf_scale` (nonzero) at `i = d - 2`.

For an error `e_j = X_j + u Z_j in B`, commutation with a `B`-row and its `u`-multiple forces both the `u`-component of `x * e^q` and the `u`-component of `u * x * e^q` to vanish, which holds if and only if the full Hermitian product `x * e^q = 0` in `B`. Hence the `E`-valued moments `sum_j m_j x_j^i e_j^q` vanish for all `i = 0, ..., d - 2`. Grouping terms by distinct finite evaluation points `x` gives sums `c_x in E`:

- At an ordinary (multiplicity-1) finite site, `m_j != 0` so `e_j != 0` implies `c_x != 0`.
- At a paired ternary site (`q = 3`, multiplicity 2), `m_1 / m_2 not in GF(9)` guarantees that `m_1 e_1^3 + m_2 e_2^3 = 0` has only the trivial solution `e_1 = e_2 = 0` over `B = GF(9)`.

If the active error weight is strictly less than `d` and occupies `s` distinct finite points, the first `s <= d - 1` (or `s <= d - 2` when infinity is occupied) moment equations form a nonsingular square Vandermonde system on distinct points, forcing all finite errors to vanish. The final moment `i = d - 2` then forces any infinity error to vanish. This proves `d_pure >= d` on active sites. For ancilla-extended codes, each ancilla has its single-site `Z` operator in the stabilizer, so any commuting error has zero `X` there and its `Z` component can be cleared modulo the stabilizer; thus `d_pure = 1` while `d_quantum = d` is preserved (for example, `[[99,52,14]]_5` has `d_pure = 1` and `d_quantum = 14`, and the saved logical witness is zero on all ancillas).

For binary codes (`q = 2`), exhaustive C++20 enumeration checks strict injectivity of all `1 + 3n + 9 C(n, 2)` syndromes of weight `<= 2`. Any nonzero normalizer element of weight `<= 4` would split into two distinct errors of weight `<= 2` with identical syndromes, so zero collisions proves `d_pure >= 5`, and the weight-5 logical witness certifies exact equality `d = 5`.

## 5. Construction Sweeps and Structural Limits

### 5.1 Quaternary (`q = 4`, 333 cells, 324 unbeaten)

The `S_64 = GF(16) + v GF(4)` family supplies 19 cells and the absolute trace-zero hyperplane `S_128` supplies 314 cells (including propagated variants); 75 records include a projective infinity site. Exact cell counts for `d = 6..19` are `9, 8, 2, 4, 56, 56, 62, 45, 17, 9, 2, 10, 17, 36`. Frobenius dependencies reduce full-support moment ranks below `4(d - 1)` to `16` at `d = 6` on `S_64`, and to `32, 60, 62` at `d = 10, 18, 19` on `S_128` (see [`catalog/ranks.txt`](../catalog/ranks.txt)).

Exhaustive affine enumeration on `S_128` at `d = 19` yields nonzero weights `88, 96, 104, 120, 128`; adding the projective infinity point yields lengths `87, 91, 95, 99` below `101`, producing the direct `+2` distance jump `[[99,37,19]]_4` together with `[[99,36,19]]_4` and `[[100,37,19]]_4`. Pure puncturing from auxiliary supports (including two punctures of a length-102 support for length-100 `d = 16` codes) multiplies surviving moments by `prod (x - p)` over removed points `p`, with every resulting matrix and witness re-certified from scratch.

### 5.2 Ternary (`q = 3`, 55 cells, 47 unbeaten)

Standard `GF(81)` scalar-weight supports yield 8 cells at `d = 6`, 4 cells at `d = 7`, and 2 cells at `d = 8`. Exhaustive enumeration of the 16-dimensional and 15-dimensional scalar kernels at `d = 11` and `d = 12` gives no winning lengths at their measured ranks, and rank screens on `GF(729) = GF(9)[v] / (v^3 - v - 1)` give no winning lengths in the `n <= 100` range.

The **41 unbeaten `d = 13` cells** at `n = 90..100` (`k = 42..52`) arise from **paired-site matrix weights on `GF(81)`**. Each evaluation point `x in GF(81)` carries a two-dimensional Hermitian form over `GF(9)` spanned by four fixed directions over `GF(3)`. The joint Hermitian Gram equations give a 144-dimensional linear kernel in 324 scalar variables; forcing selected forms to zero and decomposing nonzero forms into one or two rank-one terms (using `GF(9)`-independent multiplier directions for rank-two terms) permits more than 81 physical qudits (`n = 90..100`) while preserving full Vandermonde distance `d = 13` using all 48 independent checks.

### 5.3 Quinary (`q = 5`, 332 cells, 301 unbeaten)

All 332 codes on `S_125 = GF(25) + v GF(5)` in `GF(625)` span `d = 7..14` with counts `79, 62, 50, 41, 21, 47, 27, 5`. Exhausting the 12-dimensional `GF(5)` norm kernel at `d = 14` yields direct weights `98` and `100` (and no direct weights `96, 97, 99`), with `[[99,52,14]]_5` obtained as a degenerate ancilla extension of `[[98,52,14]]_5`. At `d = 15` and `d = 16`, measured ranks `50` and `54` give no `codetables.de` improvement through `n = 100`.

### 5.4 Binary (`q = 2`, 20 cells, 19 confirmed / possibly 20/20 covered by 2026 preprints)

The 20 binary records span `n = 244..253` at `d = 5`, built from binary BCH moment checks with even-sum symplectic replacement pairs and subcode propagation. Exact XOR-convolution projection tests over 26-bit syndrome sets found no 1D projection preserving injectivity at neighboring lengths `240..243` or `254..256` with sufficiently few checks. As disclosed in Section 2, 18 of 20 cells are covered by Girard (`arXiv:2611.08744`) and `[[244,218,5]]_2` (and likely `[[253,227,5]]_2`) by Marchesi (`hexagon:2612.01298v1`).

## 6. Reproducibility

```bash
shasum -a 256 -c SHA256SUMS
python3 verification/verify_all_740.py
```

To regenerate the four-panel summary figure (requires `matplotlib`, `numpy`, and `Pillow`):

```bash
python3 figures/generate_figure.py
```
