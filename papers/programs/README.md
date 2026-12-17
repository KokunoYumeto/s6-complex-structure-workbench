# Program sources for Papers III, IV and V

Search a table for the filename printed in the paper. The first column gives the path relative to the paper directory. The last column opens the archived source on GitHub.

| Paper | Program index | Files |
| --- | --- | ---: |
| [III](../../RECORDS.md#paper-iii) | [Fillings and recognition](III.tsv) | 182 |
| [IV](../../RECORDS.md#paper-iv) | [Fans and integral calculations](IV.tsv) | 210 |
| [V](../../RECORDS.md#paper-v) | [Monodromy and torus gluings](V.tsv) | 44 |

The tables identify files at [commit `49c514675670f2b67f81876b9e40985bea45a402`](https://github.com/KokunoYumeto/s6-complex-structure-workbench/tree/49c514675670f2b67f81876b9e40985bea45a402). Each SHA-256 digest applies to the raw archived bytes, including line endings. A program cited several times has one row. Some programs require additional inputs or the directory structure of the original computation.

For the texts, associated records and downloads by version, see the [records of the five papers](../../RECORDS.md).

## An order-six calculation

[This standalone program](order_six_example.py) works with two integral matrices of orders five and six. It checks a primitive cusp basis, a basis for the relations in the coinvariants, the Smith factors of the exterior-power maps and an invariant three-form. Its value on the indicated triple is 2, a unit at 3. These calculations concern the matrices. The topological conclusions about a gluing require separate arguments.

With Python 3.13 and SymPy 1.14 installed, run the following command from this directory.

```sh
python -B order_six_example.py
```

The program prints the arithmetic data as JSON. It uses no external data.

The archived files retain their original credits. The index was produced by GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max. On 17 December 2026 Claude Opus 5.5 (Anthropic), at effort max, gave the table for Paper III the file names that [version 3](../III/v3/) of the paper prints, from that version's program table; the archived files, their sources and their checksums are unchanged. The standalone calculation was implemented by GPT-6.3 Astra (OpenAI), in Codex at reasoning effort ultra.
