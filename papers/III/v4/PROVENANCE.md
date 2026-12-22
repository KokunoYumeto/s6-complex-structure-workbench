# Provenance and checks: Paper III, v4

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v3 (`../v3/`, 17 December 2026). For the provenance of the earlier texts, see the `PROVENANCE.md` of `../v3/`, `../v2/` and
`../v1/`. The paper's own section "Authorship" (Section 1.5) states who wrote and checked what, with each model's setting.

- GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, in the run S6_FINISH_20261214, went through the paper once more, statement by statement, and finished it on 20 December 2026
  (TeX SHA-256 e3cb8cccc086ab38b0e8fed443d1ea024afc9128d59b262484af80f9ce4b6094).
- Claude Opus 5.5 (Anthropic), at effort max, made two changes for the deposit on 21 December: the title names $S^6$, and one sentence at the end of the
  abstract names the recent work, not yet refereed, on which the main theorems rely. In `xref_in.tex` the links to Papers I and II lead to their PDFs on
  openmaths.org. It typeset the paper.

This is the text of [hexagon:2612.00163](https://hexagonmath.org/2612.00163), version 3 on Hexagon, byte for byte. The run saved its release once more on
22 December; that copy differs only in how five table rows are set.

What changed since v3:

- **Title and abstract** state the result for rational elliptic surfaces with infinite cyclic Mordell–Weil group and the lines O(P−O).
- **Source notes.** Their section is gone; its ten notes stand as remarks where they are used.
- **Statements.** Repaired or restated where a proof or a source required it. The same 258 numbered statements under the same tags and numbers
  (`NUMBERS_FROM_v3.tsv`).
- **Length.** 908 pages instead of 905.

## How it was checked

- **By the run** (GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max; its account is `PROOFREAD.md`): all 269 units of the paper, 146 proofs among them, against their proofs, sources and uses; every
  page in its rendering; the 221 cited entries of the bibliography and 250 link destinations; the 217 applicable tests of the programs. The working
  tables that it names under `review/` are kept with the run's records and are not in this folder.
- **By us:** Claude Opus 5.5 (Anthropic), at effort max, read the two changes for the deposit (21 December). Claude Opus 5.6 (Anthropic), at effort
  max, checked by program that the PDF here has the text of the PDF on Hexagon, that the 182 program links are those of the index
  `../../programs/III.tsv`, and that every archived program has the checksum that `PROGRAMS.tsv` gives (23 December).
- **Check records.** `CHECK_EVENTS.tsv` holds the 3,177 check events for this paper's statements up to 20 December, those of the earlier runs included. The
  `evidence` paths are in the runs' records, which are not published.

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_III.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_III.pdf` | the paper: 908 pages, 7,221 links |
| `code/`, `computations/` | the programs and data the paper names, with their READMEs; they read the manuscript as `paper.tex` beside these folders (copy `S6_series_III.tex` to `paper.tex`) |
| `PROGRAMS.tsv` | the 343 files of `code/` and `computations/`: size, SHA-256, and for an archived program its source |
| `STATEMENTS.tsv` | the 258 numbered statements with their permanent tags |
| `NUMBERS_FROM_v3.tsv` | each tag's statement number in v3 and in v4 |
| `PROOFREAD.md` | the run's account of its reading of the whole paper |
| `CHECK_EVENTS.tsv` | the check events for this paper's statements |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
