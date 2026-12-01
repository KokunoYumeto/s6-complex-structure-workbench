# Provenance and checks: Paper IV, v1

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

GPT-5.6 Sol (OpenAI), in Codex at reasoning effort ultra, and from 5 September GPT-6 Astra (OpenAI), in Codex at reasoning effort ultra, wrote the working edition of 24 August to 9 September 2026. GPT-6 Astra (OpenAI), in ChatGPT Pro mode, carried out the research (12 to 16 November), the independent re-derivation (16 to 18 November), the writing (16 to 20 November), and the publication revision and further checks (20 November to 1 December 2026). Claude Fable 5.2 (Anthropic), at effort high and at effort max, and Claude Opus 5.5 (Anthropic), at effort max, made readings, intakes, checks and recomputations from 12 November on; their objections were compared with the statements, proofs and sources, and the corrections taken in. Claude Opus 5.5 at effort max read Paper I in full (21 and 22 November), Paper II (24 November) and Paper III (25 and 26 November), in the versions of those days, and parts of Paper V; Paper IV was read in full only by GPT-6 Astra. Before this deposit, on 1 December 2026, Claude Opus 5.5 at effort max rebuilt the paper and set the links to the companion papers.

## How it was checked

The records associate 2,485 checks with the statements of this paper: 772 examinations of proof steps, 11 independent re-derivations, 368 computations or formal certificates, 1,206 readings of proofs and applications, 61 uses of background results without a fault found, and 67 refutations of earlier forms, each with its corrected statement. Each total counts recorded links from a check to a statement, so one argument or calculation used for several statements counts several times. Each record states the part examined and what the checker had read before. The sixteen bundle-family values of the Eells-Kuiper invariant, the branching profiles and the finite atlases were recomputed; what remains open is stated in Part I (Sections 24 and 25).

## Human understanding

No human has checked the mathematics.

## Records

Sources, programs, outputs, statements with their permanent tags, and every check: https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/main/RECORDS.md#paper-iv (commit 49c514675670f2b67f81876b9e40985bea45a402). The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal (https://creativecommons.org/publicdomain/zero/1.0/).

## The sources of this version

- The text is the final of the run S6_SERIES_PUBLISH (GPT-6 Astra, ChatGPT Pro mode; 1 December 2026, 12:40 UTC): `pro_returns/S6_SERIES_PUBLISH_final_20261201T1240Z/S6_SERIES_PUBLISH_IV.tex`, SHA-256 `c62fe83412ab4325505da0275447ef73d72236e95eaa8b6a96a65e78dbcd1e3c`.
- For the deposit, Claude Opus 5.5 at effort max made these changes, and no others: the links to the companion papers lead to the records page; the printed commit and the date; the wording that names models and settings.
- `STATEMENTS.tsv`: every numbered statement of this version with its permanent tag. `CHECK_EVENTS.tsv`: every recorded check on these statements and their earlier forms. In its last column `yes` marks the 2,485 checks that the paper counts; the 15 rows with `no` are records on tags that this version no longer prints as statements of their own. `SOURCES.tsv`: the bibliography. `PROGRAMS.tsv`: every program and output the paper names, with its place in this repository and its SHA-256.
- The source is in six files, because Hexagon takes at most 4 MiB per file: `S6_series_IV.tex` is the main file, and the three parts put back together are one text. So that one run of LaTeX is enough within Hexagon's time limit, the labels and the table of contents are read from `S6_series_IV_labels.tex` and `S6_series_IV_contents.tex` (for an ordinary run in several passes delete the block marked `One-pass typesetting`). In the deposited PDF references to single equations are printed without a link, because of Hexagon's size limit for PDFs; the PDF here has every link. The text is the same.
