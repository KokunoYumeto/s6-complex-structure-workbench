# Running the programs in Paper III

Start in the directory containing `paper.tex`. The [twelve arithmetic programs](../computations/README.md) read the manuscript or the formulas in their source. For each of the 182 linked programs in the paper, give its printed path to the loader. Use Python 3.12 or later with SymPy 1.14 and mpmath 1.3. The list includes four support modules.

```console
python computations/replay.py --list
python computations/replay.py code/tag02KO_comparison.py
python computations/replay.py code/tag02KM_analytic_cover.py --output cover-results
```

The loader reads the checksums in [inputs.json](../computations/inputs.json), prepares a separate working directory and runs the program with its assertions enabled. Use a new directory for `--output` to keep generated files. Some calculations print their results directly. The large integral matrix calculations can take several minutes. The [file index](../PROGRAMS.tsv) gives the checksums of the distributed files, including compressed inputs, and the original source addresses. The input map gives the checksum after decompression.

For programs marked `engine`, prepare the [Threefold Explorer files](../computations/Explorer/README.md) once, then add `--engine explorer-local`. For example, the following command computes the initial data for the specified OS45 example.

```console
python computations/replay.py code/III/manifolds_general_initial.py --engine explorer-local
```

The example is the last entry in `new_examples` in `code/III/manifolds_general_initial_audit.py`. The response and matrix checks for the 50 fillings and four clutch pairs use the [Explorer commands](../computations/Explorer/README.md). Only the matrix check requires SageMath. The geometric arguments in the paper specify the interpretation of the model data.

## Inputs and scope

For Theorem 22.4 run these commands from the Paper III directory.

```console
python computations/replay.py code/III/manifolds_odd_prime_AH.py --output odd_lines
python computations/replay.py code/odd_primary_tables.py --output odd_tables
python computations/replay.py code/odd_primary_weights.py
```

The first program uses the monodromies and the Tate markings for \(c=5,7\). The second starts from the elliptic profiles. Compare its JSON output with the third program's input, `computations/inputs/odd_primary.json`, as parsed JSON. In all three calculations the physical weights use the sign convention in Theorem 22.4. The vanishing test compares \(w^2\) with \(\nu^2\), or equivalently \((w/\nu)^2\) with one. The column `unit_weight_square` tests \(w^2=1\) for the physical generator. It differs from `refined_zero` on ten patterns.

The order-two calculations in Theorem 22.2 start from two descriptions of the same rows. Run these commands in the Paper III directory.

```console
python computations/replay.py code/III/manifolds_tate_markings.py --engine explorer-local --output markings
python computations/replay.py code/III/fourfolds_D2_c2_AH.py --output lines
python computations/replay.py code/tag02LB_conic.py --output conic
python computations/replay.py code/tag02LB_auxiliary_maps.py --output maps
```

The first pair uses the monodromies and the second starts with the local profile matrices and component data. Each second command takes its input table from the distributed files. The tables to compare with the first commands' outputs are `code/III/manifolds_c2_tate_markings.json` and `computations/inputs/02LB_data.json`. Compare the parsed JSON objects. The primitive first vector in the Tate table is determined up to sign. The sign convention in the proof fixes which triangles to use for the degree on the rational curve.

For Theorem 22.6 compare the results of the following commands.

```console
python computations/replay.py code/III/manifolds_mixed_prime_AH.py --output mixed_lines
python computations/replay.py code/mixed_primary_tables.py --output mixed_tables
python computations/replay.py code/mixed_primary_weights.py
```

The Tate command above computes all twelve nontrivial orders. In the first command here the inputs for orders \(10\) and \(14\) are the corresponding files in `code/III/`. The ten initial rows give \(736\) semicharacter evaluations. Counting a row once for each filling gives \(864\) evaluations on the twelve patterns. The second command produces `mixed_primary.json` from the ordered profiles. Compare it as parsed JSON with `computations/inputs/mixed_primary.json`, used by the third command. The columns `P_p` and `P_full` use the primitive fibre generator. The coefficient in the marking by the rational curve is \(P_p/(a\nu)\).

For the order-three calculation in Theorem 23.2 run

```console
python computations/replay.py code/III/fourfolds_D2_c3_AH.py --output order_three_line
python computations/replay.py code/order_three_tables.py --output order_three_tables
python computations/replay.py code/order_three_periods.py --output order_three_periods
```

The first two programs give `fourfolds_D2_c3_AH.json` and `order_three.json`. Compare the parsed JSON with the two files of those names in `computations/inputs/`. The third program uses those files and the order-three Tate markings to compare all \(27\) period bases and all seven cusp degrees. With the primitive short basis of Theorem 23.2 the doubled degrees in the order of the seven marked rows are \(50,58,70,80,50,20,80\). The field `physical_unit_difference` uses the coordinate triangles in the physical basis and is included for comparison. The order-nine class in the tables uses the suspension formula in step 7 of the proof.

For the height-integral pairs of Theorem 21.4, the driver imports [the calculation module](III/manifolds_height_integral.py). Run

```console
python computations/replay.py code/III/manifolds_height_integral_smith.py --engine explorer-local --output height-results
```

The file `manifolds_height_integral_smith.json` contains 42 matrix comparisons with Theorem 20.5, the 16 OS45 cases in Theorem 20.9, 212 calculations for the 45 residue pairs with simultaneous nonzero component classes at some site, and 45 further choices of weight and logarithm. The 212 calculations have 194 distinct inputs. At a fibre of type \(I_n^*\) with \(n\) odd the original cap is compulsory, so two requests can give the same fillings.

For orders six, fifteen and thirty in Theorem 23.4 run

```console
python computations/replay.py code/III/manifolds_three_mixed_AH.py --output mixed_three_tate
python computations/replay.py code/mixed_three_tables.py --output mixed_three_tables
python computations/replay.py code/mixed_three_weights.py
python computations/replay.py code/mixed_three_periods.py
```

Compare the parsed outputs `manifolds_three_mixed_AH.json` and `mixed_three.json` with the inputs of those names in `computations/inputs/`. The first calculation uses the Tate markings. The second starts with the ordered elliptic profiles. Its file `mixed_three_patterns.tsv` gives `t`, `P3`, `P5`, `P` and `mu` in the order of the theorem's table. Only the primes dividing `c` contribute. The last two programs use the supplied inputs for the action identities and the comparison of the period maps.

The twelve marked rows give fourteen patterns. Counting by row gives \(464\) semicharacter tests and \(52\) adapted matrices. Counting by pattern gives \(528\) semicharacter tests. The involution character \(1+\kappa\) vanishes in patterns \(1,2,5,14\). In patterns \(6,7,10\), the normal weight at the elliptic curve has square one modulo five. Dividing by the cusp weight \(\nu\) gives the common action marking, with curve coefficient \(4\) and primitive fibre coefficient \(3\). For the vanishing at order nine see step 9 of the proof.

For the seven positions of Theorem 23.6 run

```console
python computations/replay.py code/semistable_spin.py --output spin
python computations/replay.py code/semistable_index.py --output index
python computations/replay.py code/semistable_cycles.py --output cycles
python computations/residual_character_check.py
```

Compare the parsed `semistable_spin.json` with the copy in `computations/inputs/`. The index and cycle programs use that copy. Match `OS` and the zero-based `zero`. The value `P_marked` from the character equals `refined_P_from_linking_parity` for each sign. For \(e=1\) the linking numbers in increasing order of \(i_0\) are \(4,-3,-3,4\) for OS45 and \(-18,7,-18\) for OS55. Reversing the sign reverses the linking numbers and preserves \(P\). The fourth command starts from the elliptic data in Definition 15.1.

To compare the two choices of triangles, prepare `explorer-local` as above and run

```console
python computations/replay.py code/III/fourfolds_D2_2power_AH.py --output tate
python computations/replay.py code/III/manifolds_even_critical_cycles.py --engine explorer-local --output comparison
python computations/replay.py code/III/fourfolds_D2_frame_certificate.py --output frame
```

The first program computes the character and degree from the Tate periods on both fans. The other two give the linking numbers and parity residues for the coordinate triangles in the short basis returned by Smith reduction. Compare the parsed `manifolds_even_critical_cycles.json` with the supplied table in `code/III/` used by the frame and cycle programs. Taking the coordinate triangles with long basis \(BC^{-1}\) gives the `coordinate_fan_linking` column. The prescribed triangles use \(SC,B\) for the primitive vector with first nonzero entry positive. The two characters and the two parities differ at OS45 positions \(2,3\) and OS55 positions \(2,4\). On OS55 at position \(4\) the first short vector from Smith reduction has the opposite sign, which also affects the comparison integer.

For Theorem 23.8 use the following commands. Prepare `explorer-local` as above for the link calculation.

```console
python computations/replay.py code/residual_geometry.py --output geometry
python computations/replay.py code/III/fourfolds_D2_remaining_AH.py --output marking
python computations/replay.py code/III/manifolds_extended_critical_cycles.py --engine explorer-local --output links
python computations/replay.py code/III/maps_D2_II_frame_checks.py --output kernel
python computations/replay.py code/residual_comparison.py --output fans
python computations/replay.py code/residual_wall.py
```

The first four commands produce the five tables used by the fifth. Compare their parsed JSON with the tables in `computations/inputs/`. The large link table there is gzip-compressed. In `residual_geometry.json`, `variants` distinguishes the original type-II cap from the logarithmic cap. Four of the seven marked inputs admit both, giving eleven patterns. The Tate calculation includes the semistable positions in its \(1056\) semicharacter tests and \(62\) adapted matrices. At order twenty it gives both coefficient projections.

In `residual_comparison.json` read `marked_K` and `marked_P` for the prescribed triangles in the short basis \(SC_*\). The \(158\) link computations in `manifolds_extended_critical_cycles.py` use coordinate triangles in the short basis given by Smith reduction. Their integers give `coordinate_K` and `coordinate_P`. The values of \(P\) differ between the two fans at patterns \(32,34,213,231,246,250,258,260\). For a finite cap use its primitive level in the central surface to pair with a generator. The ordinary three-torus can have smaller order. The wall calculation distinguishes the three individual degrees from their sum and verifies the inverse relation maps for both signs.

For the seven \(J\)-covers of Theorem 14.2, `tag02KM_analytic_cover.py` continues the roots of the seven Weierstrass models around the two branch points. The input `computations/inputs/02KM_initial_passports.json` specifies three pairs of branch permutations. The program compares these with the corresponding actions on sheets. In `tag02KM_dessin_transport.py` the two simultaneous relabellings in row 7 are the identity and the reversal of four labels. The identification in the proof fixes sheet zero. The section-index calculation uses `tag02KM_section_algebra.py` for the seven cocycles of Theorem 14.2 and the four of Theorem 14.4. Integral preimages of the five fibre relations may differ by elements of the kernel. Multiplication by the relation matrix verifies each lift.

For the four semistable families of Theorem 14.4, `manifolds_semistable.py` gives the Smith forms for \(2924\) choices of parameters. Compare its four output objects with `computations/inputs/manifolds_semistable.json`. The comparison program uses these objects for both orders of the graph blocks. The separate minor calculation in `tag02KN_graph_minors.py` uses \(12182\) choices, including \(1320\) with \(n=0\).

The auxiliary calculations for Theorem 20.9 use the component pairs in `computations/inputs/02LS_geometry.txt`. For Theorem 24.4 the program `III_weighted_OS45_checks.py` performs the 137 OS45 checks. The public source has 142 checks in all, including two further divisor tests and three fourfold tests.

The catalogue in `computations/inputs/02LG_catalogue.txt` gives 172 natural rows, 495 patterns and 162 minimal patterns. The residual calculation uses the 18 marked assignments in Problem 27.4. The 59 sphere patterns lie on 50 initial rows. For the collision covers in Theorem 12.4, `tag02OG_arithmetic.py` supplies the maps in `computations/inputs/02OG_maps.json`.

The 182 links in the paper identify the published sources. Use the local paths printed in the table for the commands. In `PROGRAMS.tsv`, `file` and `sha256` identify a supplied file and its checksum. For each linked program, `source` and `source_sha256` give the public source address and its checksum. The loader lists three modes.

* `direct` runs the supplied program on the listed inputs.
* `responses` compares the saved responses of Threefold Explorer with the input family and the four separate clutch pairs.
* `matrix` computes the cones and groups from the marked cochain models.

The S6 programs and numerical tables are AI-produced, principally by GPT-6 Astra (OpenAI), ChatGPT Pro mode. The individual sources and Paper III give the attributions. Philip Engel is the author of [Threefold Explorer](../computations/Explorer/README.md). GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max, produced the input map, launcher, portable source files, instructions, signed cellular boundary formulas in the two invariant-Chern programs, the distinct-input count for Theorem 21.4 and the evaluation of the physical support on the prescribed triangles in the line programs of Sections 22 and 23, including the common normalization of the weights in Theorems 22.4, 22.6 and 23.4. The component spheres have their complex orientations. In Theorem 21.2 the attaching degree of each lifted component cell on the positively oriented scalar circle is \(-c_i\).

## Sources for the smooth types

Theorem 14.6 uses the normal framing, the Euler class and the linking form to identify the oriented smooth type. The program `tag02KO_comparison.py` checks the coordinate and gluing maps. For the unmarked spin five-manifold with \(H_2\cong(\mathbb Z/m)^2\), see also Reiser’s account of Smale’s classification in the opening paragraph of §4.3, p. 17 of [arXiv:2401.06587v3](https://arxiv.org/abs/2401.06587v3). The proof in Paper III specifies the marking.

* D. Barden, [Simply Connected Five-Manifolds](https://doi.org/10.2307/1970702), *Annals of Mathematics* **82** (1965), no. 3, 365–385.
* Fernando Galaz-García and Philipp Reiser, [Free torus actions and twisted suspensions](https://doi.org/10.1017/fms.2024.141), *Forum of Mathematics, Sigma* **13** (2025), e3, 1–31.
* Philipp Reiser, [Positive Ricci Curvature on Twisted Suspensions](https://doi.org/10.1093/imrn/rnae231), *International Mathematics Research Notices* **2024** (2024), no. 22, 14115–14137.
* A. V. Zhubr, [Classification of simply connected six-dimensional spinor manifolds](https://doi.org/10.1070/IM1975v009n04ABEH001498), *Mathematics of the USSR-Izvestiya* **9** (1975), no. 4, 793–812, translated by R. A. Jensen from the [Russian original](https://www.mathnet.ru/eng/im2054), *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* **39** (1975), 839–859.
