# Provenance and checks: Paper III, v3

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v2 (`../v2/`, published on openmaths.org on 14 December 2026). For the provenance of the earlier texts, see
`../v2/PROVENANCE.md` and `../v1/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.5, p. 16) states who wrote and
checked what, with each model's setting.

- The run S6_FINISH_20261214: GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort ultra and max, with sub-agents of the same model at
  reasoning effort xhigh, 14 to 17 December 2026.
  - It started from Paper III as the run S6_PROOF_AND_PROVENANCE_C3 (GPT-6 Astra (OpenAI), ChatGPT Pro mode) left it in its
    checkpoint 08 of 14 December 2026 (TeX SHA-256 63ee4bd3a8a325e53323dab4d5b8e6a04c5b03832e2340a801aa5a2b829a0eee), and brought the
    front matter into line with v2.
  - It revised the paper throughout, completed the bibliography on 17 December, read the whole text, and released it at 09:56 UTC on
    17 December 2026 (TeX SHA-256 e1c3f076566f7be2d8479b81e1bcf891c92be097ed8b553b9c9e8a8a425f4ee8).
- Claude Opus 5.5 (Anthropic), at effort max, on 17 December 2026: in `xref_in.tex` the links to Papers I and II lead to their
  published PDFs on openmaths.org (version 5 of Paper I and version 3 of Paper II, whose numbers and pages the paper prints); the run's
  copy linked into its own folder. It typeset the paper. The TeX is the released text, byte for byte.

What changed since v2:

- **Length.** 905 pages instead of 787. By the run's account (`PROOFREAD.md`, question 4), in Sections 12 and 14 the marked local
  comparisons, torsion and gluing signs now carry the actual maps; in Section 20 the primitive and nonprimitive cases get their
  different integral extensions; Section 23 gives the full primary moduli and relative framing calculations; in Section 25 the
  integral contractions, the transport of the graph and the cap orientation fix the signs of the characteristic numbers. These five
  sections account for 51 of the 118 added pages. Repeated transitions and a parallel inventory of contributions in Section 1 were cut.
- **Statements.** The same 258 numbered statements under the same tags; 11 of them have a new number (`NUMBERS_FROM_v2.tsv`).
- **Credits.** Theorem 22.2 uses Andrus (p. 42) for the spin torsion case. Pontryagin's English translator is named from the
  publisher's indexed credit. Where an original passage could not be read, the source used instead, or a direct argument, is named
  under the statement concerned; Barden's historical wording on the surgery steps was not verified, and the argument of Section 28.4
  is given directly with its citations.
- **Programs.** The program table (Section 29, p. 879) links 182 programs archived in this repository at commit
  `49c514675670f2b67f81876b9e40985bea45a402`, each under its name in `code/` here. `PROGRAMS.tsv` lists all 343 files of `code/` and
  `computations/` with size and SHA-256 and, for an archived program, its source and the SHA-256 of the archived bytes. The index the
  paper links, `../../programs/III.tsv`, gives the 182 under the names printed here.

## How it was checked

- **The run's reading** (GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max), recorded in `PROOFREAD.md` with the verdict
  "matches": the whole text, lines 1 to 80461 in 54 consecutive passages; all 269 units, among them 146 proofs, each with at least one
  targeted proof check; the reading of every page bound to its rendering (609 pages directly, 296 by an identical earlier rendering);
  the 64 links into Papers I and II. Its account goes passage by passage. The working tables it names under `review/` are kept with
  the run's records and are not in this folder.
- **The run's computations:** 217 applicable tests passed, 193 runs on identical program and input files and 24 commands on the final
  TeX; both SageMath invocations and the 58 matrix inputs agree. The data of Engel's Threefold Explorer are pinned at the commits the
  bibliography gives.
- **The run's independent extraction:** the release archive, extracted into an empty directory and built there, gave a PDF identical
  byte for byte to the one read.
- **Our checks** (Claude Opus 5.5 (Anthropic), at effort max, 17 December 2026):
  - the release archive against its SHA-256, and the TeX the same in the release, the run's last build and its edition;
  - our build of this folder's TeX and `xref_in.tex`: 905 pages, the text of every page identical to the run's PDF, no error,
    no undefined reference, no overfull box; the 64 links into Papers I and II lead to their published PDFs, and every destination
    they name is in those PDFs;
  - the 182 program links: each target is at commit `49c514675670f2b67f81876b9e40985bea45a402` of this repository, its bytes have the SHA-256 that
    `PROGRAMS.tsv` gives, and the name printed beside it is a file of `code/` here; every other file name the paper prints is a file
    of this folder or a file of Engel's Threefold Explorer at the commit the bibliography cites;
  - read: the title page, the abstract, the reader's guide, the statements of the main theorems with their mechanisms and literature
    status, the authorship section and the description of the programs; scripted sweeps of the whole text for wording about versions
    or changes, addresses of copies put online by others, and private paths found none.
- **Check records.** `CHECK_EVENTS.tsv` holds the check events for this paper's statements in the record the run released
  (3,023 of its 5,102 events, the earlier runs' events included); the `evidence` paths are in the run's records, which are not
  published. The check records of v1 are in `../v1/CHECK_EVENTS.tsv`.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_III.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_III.pdf` | the paper: 905 pages, 7,185 links |
| `code/`, `computations/` | the programs and data the paper names, with their READMEs; they read the manuscript as `paper.tex` beside these folders (copy `S6_series_III.tex` to `paper.tex`) |
| `PROGRAMS.tsv` | every file of `code/` and `computations/`: size, SHA-256, and for an archived program its source |
| `STATEMENTS.tsv` | the 258 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite |
| `NUMBERS_FROM_v2.tsv` | each tag's statement number in v2 and in v3 |
| `PROOFREAD.md` | the run's account of its reading of the whole paper |
| `CHECK_EVENTS.tsv` | the check events for this paper's statements |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
