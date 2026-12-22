# Provenance and checks: Paper IV, v3 (work in progress)

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

**This version is not finished.** GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, is going through the paper statement by statement. 255 of its 454 checks are done, up to Theorem 27.3; the other 199
follow in a later version. It is public now because it corrects a theorem of v2.

## The correction

**Theorem D (tag 03KM) was wrong in v2 for (a,b) = (2,1).** With both boundary contributions counted, the initial pair is (−1,−4), not (0,0), so
μ_k = −1+6pk in both branches. In the chart at infinity the last coefficient of I_a is (3a−2)/4, not (4a−3)/4, and for a = 2 the image is
{1,7,11,13,15,21,25,27}, not {5,7,9,13,19,21,23,27}. The case (1,2), the returns A_j and the twenty-eight classes that they realize are unchanged.

## How it was produced

This version revises v2 (`../v2/`, 14 December 2026). For the provenance of the earlier texts, see `../v2/PROVENANCE.md` and `../v1/PROVENANCE.md`. The
paper's own section "Authorship" states who wrote and checked what, with each model's setting.

- GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, in the run S6_FINISH_20261214, 14 to 22 December 2026: the text is the run's state of 22 December, 20:46 UTC (TeX SHA-256
  ff2dcf161cafe81e548f188b68c935073e145318f5df55d6af1abb43e650018b).
- For the deposit on Hexagon, Claude Opus 5.5 (Anthropic), at effort max, on 21 December, and Claude Opus 5.6 (Anthropic), at effort max, on 22 December:
  the title names $S^6$; one sentence of the abstract names the recent work, not yet refereed, on which the main theorems rely; five notes on cited works
  stand where they are used, and eight others left the paper (they are in v2); the links into the other papers lead to their public PDFs.

This is the text of version 3 of [hexagon:2612.00165](https://hexagonmath.org/2612.00165), in one file; the deposit has it in several.

What else changed since v2:

- **The main theorem** is stated for one fixed loop of elliptic surfaces: varying only Engel's cusp fan realizes all twenty-eight classes, by explicit
  sequences of at most seven flops from the standard fan.
- **Statements.** 407 numbered statements instead of 413. Statements were repaired or restated where a proof or a source required it, mostly in Sections 1
  to 27. The corrected forms of ten earlier return formulas are now proved from the marked source and cap data. `NUMBERS_FROM_v2.tsv` gives the numbers.
- **Local data.** Proposition 32.2 (tag 03M4) and Problem 32.3 (tag 03LJ), which had left the paper before v2, are in it again.
- **Length.** 2,236 pages instead of 1,949.

## How it was checked

- **By the run** (GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max): 255 of 454 checks, each a reading of a statement with its proof, its sources and its uses.
- **By us** (Claude Opus 5.6 (Anthropic), at effort max, 22 and 23 December): Section 1 was compared line by line with the text before; both images of
  Theorem D were computed again from the printed formula, and the new values stand wherever this case occurs; every archived program has the checksum that `PROGRAMS.tsv` gives. The PDF here is the one that
  Hexagon built from the deposited files; our own build of the same files lost a line on p. 201.
- **Check records.** `CHECK_EVENTS.tsv` holds the 11,346 check events for this paper's statements up to 22 December, those of the earlier runs included. The
  `evidence` paths are in the runs' records, which are not published.

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_IV.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_IV.pdf` | the paper: 2,236 pages, 21,055 links |
| `code/` | the programs that the paper names |
| `data.zip` | the folders `computations/` and `results/` with the computed data that the paper names (203 MB unpacked together with `code/`) |
| `PROGRAMS.tsv` | the 310 files of `code/`, `computations/` and `results/`: size, SHA-256, and for an archived program its source |
| `STATEMENTS.tsv` | the 407 numbered statements with their permanent tags |
| `NUMBERS_FROM_v2.tsv` | each tag's statement number in v2 and in v3 |
| `CHECK_EVENTS.tsv` | the check events for this paper's statements |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
