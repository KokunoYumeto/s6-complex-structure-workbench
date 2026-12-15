# Exact arithmetic checks for Paper III

Programs by **GPT-6 Astra (OpenAI), ChatGPT Pro mode**, run `S6_PROOF_AND_PROVENANCE_C2`, 13 December 2026. The first ten programs were written by `/root/i_arithmetic_edit`. The two `independent_` programs were independently written by `/root`; their portable input/output adaptation was made by `/root/i_arithmetic_edit` without changing the mathematical algorithms or assertions.

These programs accompany the formulas and finite tables in Paper III. Their mathematical inputs are either read from the adjacent `../paper.tex` or explicitly transcribed in the program, as its docstring states. They use Python 3 and SymPy. They do not download data, import earlier review outputs, or require the original workspace layout.

Run any program from any working directory, for example:

```bash
python /path/to/papers/III/computations/sphere_pattern_check.py
```

Each program uses the adjacent manuscript by default and prints a concise result. A failed assertion or comparison gives a nonzero exit status. Two optional arguments are supported:

```bash
python sphere_pattern_check.py --paper /path/to/paper.tex --receipt /path/to/check_receipt.json
```

The full JSON receipt is written only when `--receipt` is supplied. No receipt is written into this directory by default. Receipts for the present run are in the private review records.

| Program | Exact scope | Present portable run |
|---|---|---|
| `three_family_marking_check.py` | Three families' integral and mod-two invariant covectors, exterior-cube invariants, both marking inverses, and a symbolic six-frame determinant. Inputs explicitly transcribed from the manuscript. | All assertions pass; no aggregate assertion count is claimed. |
| `marked_profile_arithmetic_check.py` | Source discriminants and derivative numerators, exact monodromy/cocycle/height identities, finite passports, quotient identities and reciprocal origin/normal-kernel maps. | 54 checks pass. |
| `classification_arithmetic_check.py` | Actual ordered profile matrices/cocycles, natural and vertically corrected component equations, finite row counts, and four parameter constraints. | 243 checks pass. |
| `fundamental_group_lattice_check.py` | Actual profile and normal-closure tables, every printed Bezout witness, primitive cusp matrices, and both exceptional odd-star bases. | 441 checks pass. |
| `sphere_pattern_check.py` | The 59-pattern table, 102 finite positions, local quotient/norm/Smith witnesses, and the 198, 228, 282 and 495 pattern counts with their stated domains. | 1,807 checks pass. |
| `weighted_profile_matrix_check.py` | Primitive profile images, all 172 weight-one graph/wedge images, fixed-normal graph images, weighted Engel polynomial identities and the 495/459 starred-cap pattern scopes. | 717 checks pass. |
| `vertical_correction_presentation_check.py` | Sixteen OS45 fillings: actual profile inputs, complete 23-by-59 integer bar presentations, Smith quotients and primitive vanishing lattices. | 97 checks pass. |
| `residual_character_check.py` | Seven critical-cycle degrees, four integral character representatives by exact Green inversion, cusp wall matrices and five physical bivectors. | 27 checks pass. |
| `weighted_os45_check.py` | Full sixteen-cell cusp kernel and 23-by-59 bar matrix, cyclic cochain, critical bivector/prism identity, component values, primitive cubic and finite localization sums. | 480 checks pass. |
| `os49_integral_check.py` | All three exterior degrees of the printed parabolic matrices and contractions, source cubic, symbolic period/root laws, one exceptional square, and the universal block identity giving \(b^2=-8k\). | 87 checks pass. |
| `independent_sphere_pattern_check.py` | Separate reconstruction from the actual adjacent manuscript's Q110 profile matrices and the complete printed witness table in 02L1: 172 natural rows, 164 cap patterns, 162 coprime patterns, all 59 sphere witnesses and the 12/4/5 profile alternatives. | 1,527 checks pass. |
| `independent_involution_check.py` | Independently transcribed monodromy/semicharacter identities, six-ray support-function intersection, the full mod-two exterior localization ring and the corrected Andrus substitutions. This program uses the transcribed inputs and does not read `--paper`. | 375 checks pass. |

The present portable run invoked every program once from `/tmp` without overriding its manuscript path. Only input/output handling and complete program credit were changed when these copies were prepared. The mathematical witnesses and assertions were retained. In the independent sphere-pattern program, the Q110 and 02L1 units are now read directly from the adjacent manuscript with the same unit boundaries as the original independently read excerpts; no private review path is required.

These are bounded arithmetic checks. The first ten are by the primary editor; the final two preserve the separate reader's independent mathematical implementation, while their portability replay is an adaptation check. None of these programs proves the geometric realizations, smooth seam comparisons, orientation of the cap Euler index, imported human theorems, full classification, or final typesetting. The manuscript supplies the relevant arguments, and the separately attributed reviews retain their own scopes. In particular, the OS49 square identity is distinct from the geometric argument determining the cap coefficient.
