# Provenance and checks: Paper I, v6

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v5 (14 December 2026; see `../v5/PROVENANCE.md`).

- GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, read Papers I and II in full on 29 December 2026 and wrote the changes of this version. Among them:
  - Proposition 11.11 (p. 88), step 2: one component of the inverse image covers the irreducible curve, which allows isolated points; Theorem 11.12 stands.
  - Remark A.5 (p. 382) credits Zhangchi Chen (arXiv:2609.26706v2, Theorems A and B) for the Oka result it compares with.
  - The title page states the scope of the human reading; the references name the editions that supply the cited pages; new DOI targets.
- Claude Opus 5.5 (Anthropic), at effort max, read the whole difference from v5 on 30 December 2026 (`CHANGES_from_v5.diff`); its account is `PROOFREAD.md`.
- The unchanged text keeps the readings of v5: the whole-manuscript proofread by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 14 December 2026.

## Build

The PDF here is a local build (MiKTeX pdfTeX 1.40.29, 31 December 2026) of exactly these sources, 435 pages. The deposited text differs from these sources only by the coordination line on the title page (see `RELEASED.md`); Hexagon's build of the deposited files has the same text on every other page, the same 136 bookmarks and 3,963 links (compared on 30 December 2026, 23:06 UTC).

## Not made for this version

`STATEMENTS.tsv`, `CHECK_EVENTS.tsv`, `PROGRAMS.tsv` and the table of numbers from the version before were not made for v6. Those of v5 describe the statements; all 361 numbered statements keep their numbers.
