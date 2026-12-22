# Running the programs in Paper IV

Start in the directory containing `paper.tex`. Use CPython 3.13 with
[SymPy 1.14 and mpmath 1.3](../computations/requirements.txt).
Keep Python assertions enabled. The files for the calculations are
included in the paper's source package.

Give the [loader](../computations/replay.py) one or more paths from
the program table. For example, to check the \(28\) selected \(I_3\)
witnesses against the table in the paper, run

~~~console
python computations/replay.py code/tag02TC_witnesses.py
~~~

The loader checks the files against [inputs.json](../computations/inputs.json)
and runs the prerequisites in order. It uses a temporary directory.
To keep the inputs and results, choose a new directory with `--output`.
The calculation of the selected \(I_3\) atlas uses the following command.

~~~console
python computations/replay.py code/tag02TC_atlas.py --output atlas
~~~

The [distributed arrays](../results/selected_i3/) and the files generated
in `atlas/results/selected_i3/` use the same order of cones and faces.
The \(19\) programs in [selected_i3](selected_i3/) compute the fans and
the characteristic sums for 02TC. The physical pair \((47,-4)\) gives the
initial integer \(8\). The search bound on basis entries is \(18\).
The \(28\) displayed words have length at most \(7\).

Use `--list` to see all \(210\) program paths or `--all` to run them.
The full calculation can take more than an hour. Allow at least 1 GiB
of free space for the inputs and results. Some programs report their
values on the console. The [file index](../PROGRAMS.tsv) gives sizes
and SHA-256 digests. The source column points to the program used as
the basis of each calculation in the public archive. Use the local paths
and the loader for the conventions and inputs of Paper IV.

## The sixteen directed classes

For 02TD the command below runs the six [periodic fan programs](periodic_fans/).

~~~console
python computations/replay.py code/tag02TD_periodic_fans.py
~~~

The [calculation from the printed data](../computations/K107_replay/README.md)
also includes the directed prism equations. Its guide gives the commands,
normalization, subdivision order and meaning of each array. The closed
pair \((-3,24)\) and the contribution \((6,-12)\) of the six lower doubles
give the relative inner pair \((3,12)\). The outer pair is \((-3,-12)\).

## The doubled point line

For 02TI the lattice module compares determinants and adjugates on
\(625\) matrices. The four model chains test the edge calculation on
\(1,2,3,32\) intervals. Run these optional comparisons in a writable
copy of the paper directory.

~~~console
python -B code/tag02TI/lattice.py
python -B code/tag02TI/edge_chain.py --examples
~~~

The second command writes `results/tag02TI/model_chains.json`.
The loader uses the common fan of 02TI to calculate its actual edge.

## Credits

The mathematical programs are by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
and GPT-6.3 Astra (OpenAI), in Codex at reasoning efforts ultra and max.
The program headers and the guide to the sixteen directed classes specify
the roles. The loader, input map and file index are by GPT-6.3 Astra
(OpenAI), in Codex at reasoning effort max.
