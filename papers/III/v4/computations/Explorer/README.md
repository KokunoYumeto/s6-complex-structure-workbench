# Fifty fillings and four pairs of clutch choices

From the directory containing Paper III’s `paper.tex`, run the offline comparison with Python 3.12 or later.

```console
python computations/Explorer/run_ku.py
```

This command runs `code/tag02KU_responses.py` offline. It constructs 50 filling choices from the eight catalogue rows, checks all 50 responses, and compares eight further responses in four pairs. Of the 50 choices, 24 have trivial fundamental group and three have the integral cohomology of a sphere. All three have trivial fundamental group. The four pairs use \(P=nG\), \(Q=G\) and a further smooth fibre with two clutch choices. They contribute to neither count.

The eight rows of `configuration_rows.tex` give the Oguiso–Shioda number, generator height, reciprocal height and configurations in Definition 12.12. To match a repeated fibre, take its occurrences in order. The program expands the rows into 21 profiles and chooses a filling at each additive occurrence. The [configuration table](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/49c514675670f2b67f81876b9e40985bea45a402/pro_returns/S6_09_PAPERS_final_20261117T0601Z/S6_09_PAPERS_III.tex#L41341-L41348) and [58 response files](https://github.com/KokunoYumeto/s6-complex-structure-workbench/tree/49c514675670f2b67f81876b9e40985bea45a402/pro_returns/S6_04_MAPS_MANIFOLDS_checkpoint_12_20261116T0243Z/S6_04_MAPS_MANIFOLDS/records/manifolds_explorer_runs) are from the S6 workbench. The loader verifies each response against `responses.tsv`.

## Recomputing the matrices

The separate matrix program `code/tag02KU_matrices.py` requires SageMath 10.9. The first command below downloads the exact local cochain models and engine from [Philip Engel’s Threefold Explorer](https://github.com/philip-engel/philip-engel.github.io/tree/cfe53e0454fdd167adfab00c69e602341b105e40/threefold-explorer) to a local folder and checks the files against `explorer_files.tsv`. Run the second command with the Python interpreter of a SageMath 10.9 environment. For example, a conda-forge environment with Python 3.12 and sagelib 10.9 provides this interpreter. It runs the matrix program and writes the witnesses to a new directory.

```console
python computations/Explorer/prepare_explorer.py explorer-local
python computations/Explorer/run_ku.py --engine explorer-local --output matrix-witnesses
```

Use a fresh output directory for each matrix run. Philip Engel licenses the engine code under the [MIT License](https://github.com/philip-engel/philip-engel.github.io/blob/cfe53e0454fdd167adfab00c69e602341b105e40/threefold-explorer/LICENSE-CODE.txt). He [reserves the rights](https://github.com/philip-engel/philip-engel.github.io/blob/cfe53e0454fdd167adfab00c69e602341b105e40/threefold-explorer/COPYRIGHT.md) to the local-model database and its compressed archive. Keep the downloaded database local. The folder `matrix-witnesses` contains `ku_matrix_summary.json`, `ku_model_index.json`, `explorer_sources.json` and one file in `matrix_replay/` for each of the 58 inputs. There are 32 local models at 228 sites. Each file gives the cochain pairs, boundary maps, cone, Smith factors and presentation of the fundamental group. The incoming Smith factors give the torsion in cohomology. For the free rank subtract the ranks of both adjacent differentials from the rank of the cochain group. For the geometric hypotheses on the marked maps see the proof of 12.13 in Paper III.

GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the response and matrix programs. GPT-6.3 Astra (OpenAI), in Codex at reasoning effort ultra, wrote the loaders and, at reasoning effort max, the input checks, output routines and instructions for the matrix calculation.
