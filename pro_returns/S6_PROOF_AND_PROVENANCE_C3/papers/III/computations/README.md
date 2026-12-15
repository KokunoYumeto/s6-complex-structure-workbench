# Exact arithmetic checks for Paper III

Programs by **GPT-6 Astra (OpenAI), ChatGPT Pro mode**, run `S6_PROOF_AND_PROVENANCE_C2`, 13 December 2026. The first ten programs were written by the primary editor in that model setting and run. The two `independent_` programs preserve a separate reader's independent mathematical implementation, also by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run `S6_PROOF_AND_PROVENANCE_C2`; their portable input/output adaptation used the same model setting and run without changing the mathematical algorithms or assertions. Public credit and dependency documentation were updated by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run `S6_PROOF_AND_PROVENANCE_C3`, 14 December 2026.

These programs accompany the formulas and finite tables in Paper III. Their mathematical inputs are either read from the adjacent `../paper.tex` or explicitly transcribed in the program, as its docstring states. They use Python 3 and SymPy. The programs `vertical_correction_presentation_check.py` and `weighted_os45_check.py` require **SymPy 1.14 or later**, including `smith_normal_decomp`. The C3 compatibility environment is Python 3.12.16 with SymPy 1.14.0; `requirements.txt` declares the supported SymPy minimum. They do not download data, import earlier review outputs, or require the original workspace layout.

From the directory containing `paper.tex`, run a program as follows:

```bash
python computations/sphere_pattern_check.py
```

Each program uses the adjacent manuscript by default and prints a concise result. A failed assertion or comparison gives a nonzero exit status. Two optional arguments are supported:

```bash
python computations/sphere_pattern_check.py --paper paper.tex --receipt sphere_pattern_receipt.json
```

The full JSON receipt is written only when `--receipt` is supplied. No receipt is written into this directory by default. The named receipt in the command is created by that invocation; it is an optional output, not a required input.

| Program | Exact scope | Recorded C2 portable run |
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

The recorded C2 portable run invoked every program once from a directory outside the paper directory without overriding its manuscript path. Only input/output handling and complete program credit were changed when these copies were prepared. The mathematical witnesses and assertions were retained. In the independent sphere-pattern program, the Q110 and 02L1 units are now read directly from the adjacent manuscript with the same unit boundaries as the original independently read excerpts; no private review path is required.

These are bounded arithmetic checks. The first ten are by the primary editor; the final two preserve the separate reader's independent mathematical implementation, while their portability replay is an adaptation check. None of these programs proves the geometric realizations, smooth seam comparisons, orientation of the cap Euler index, imported human theorems, full classification, or final typesetting. The manuscript supplies the relevant arguments, and the separately attributed reviews retain their own scopes. In particular, the OS49 square identity is distinct from the geometric argument determining the cap coefficient.

The C3 compatibility replay on 14 December 2026 ran `python computations/vertical_correction_presentation_check.py` and `python computations/weighted_os45_check.py` from the directory containing `paper.tex`, with Python 3.12.16 and SymPy 1.14.0. The results were 97/97 and 480/480, respectively, with zero exit status and empty standard error. These are fresh executions of the preserved C2 mathematical implementations.
