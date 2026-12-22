# Exact arithmetic checks for Paper III

**GPT-6 Astra (OpenAI), ChatGPT Pro mode**, wrote the twelve programs and their input and output routines. The two programs with prefix `independent_` implement the calculations separately, without sharing routines or computed arrays with the first ten.

For the programs whose printed paths start with `code/`, see the [source programs and input instructions](../code/README.md). For the matrix calculations, see [Threefold Explorer](Explorer/README.md).

The programs use the formulas and finite tables of Paper III. Each docstring identifies the data read from `paper.tex` or transcribed in the program. Use Python 3.12 or later and SymPy. The two programs `vertical_correction_presentation_check.py` and `weighted_os45_check.py` use `smith_normal_decomp` and require **SymPy 1.14 or later**. Python 3.12.16 and SymPy 1.14.0 are a compatible pair. See [requirements.txt](requirements.txt) for the version constraint. These calculations run offline.

From the directory containing `paper.tex`, run

```bash
python computations/sphere_pattern_check.py
```

Programs that read the paper use the adjacent `paper.tex` by default. A failed assertion or comparison gives a nonzero exit status. To specify a manuscript and save the complete JSON output, run

```bash
python computations/sphere_pattern_check.py --paper paper.tex --receipt sphere_pattern_receipt.json
```

Without `--receipt` the program prints a short result. With this option it also writes the JSON file at the path you supply.

| Program | Scope | Expected result |
|---|---|---|
| `three_family_marking_check.py` | Three families' integral and mod-two invariant covectors, exterior-cube invariants, both marking inverses, and a symbolic six-frame determinant. Inputs explicitly transcribed from the manuscript. | All assertions pass. |
| `marked_profile_arithmetic_check.py` | Source discriminants and derivative numerators, exact monodromy/cocycle/height identities, finite passports, quotient identities and reciprocal origin/normal-kernel maps. | 54 checks pass. |
| `classification_arithmetic_check.py` | Ordered profile matrices and cocycles, component equations for the natural line and its vertical twists, finite row counts and the Jacobians of the twelve coefficient constraints in each of the four cases of Theorem 14.4. | 243 checks pass. |
| `fundamental_group_lattice_check.py` | Profile and normal-closure tables, every printed Bézout witness, primitive cusp matrices, and both exceptional odd-star bases. | 441 checks pass. |
| `sphere_pattern_check.py` | The 59-pattern table, 102 finite positions, local quotient/norm/Smith witnesses, and the 198, 228, 282 and 495 pattern counts with their stated domains. | 1,807 checks pass. |
| `weighted_profile_matrix_check.py` | Primitive profile images, all 172 weight-one graph/wedge images, fixed-normal graph images, weighted Engel polynomial identities and the 495/459 starred-cap pattern scopes. | 717 checks pass. |
| `vertical_correction_presentation_check.py` | For the sixteen OS45 fillings, compute the \(23\times59\) integral bar presentations, Smith quotients and primitive vanishing lattices. | 97 checks pass. |
| `residual_character_check.py` | Seven critical-cycle degrees, four integral character representatives by exact Green inversion, cusp wall matrices and five physical bivectors. | 27 checks pass. |
| `weighted_os45_check.py` | Full sixteen-cell cusp kernel and \(23\times59\) bar matrix, cyclic cochain, critical bivector/prism identity, component values, primitive cubic and finite localization sums. | 480 checks pass. |
| `os49_integral_check.py` | All three exterior degrees of the printed parabolic matrices and contractions, source cubic, symbolic period/root laws, one exceptional square, and the universal block identity giving \(b^2=-8k\). | 87 checks pass. |
| `independent_sphere_pattern_check.py` | From the matrices in Definition 15.1 and the cap criteria, reconstruct the 172 natural rows, 164 cap patterns, 162 coprime patterns, 59 sphere witnesses in Theorem 17.4 and \(12/4/5\) alternatives in Corollary 17.6. | 1,527 checks pass. |
| `independent_involution_check.py` | Monodromy and semicharacter identities, six-ray support intersection and the mod-two localization ring. The final four tests concern the two examples in the remark on Andrus’s classification after Theorem 13.9. They test the lift at order two and the cubic orbit at order six. All inputs are transcribed in the program. | 375 checks pass. |

The counts in the table are numbers of program checks. They describe the finite or symbolic part of each argument. The geometric realizations, gluing maps, orientations and classification results are proved in the paper. For example, `os49_integral_check.py` verifies the square identity. The orientation of the cap determines the sign of the Euler index.
