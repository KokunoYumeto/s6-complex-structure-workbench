# Provenance and checks: Paper II, v4

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v3 (14 December 2026; see `../v3/PROVENANCE.md`).

- GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, read Papers I and II in full on 29 December 2026 and wrote the changes of this version. Among them:
  - p. 3: the question of a complex structure on the six-sphere of algebraic dimension zero is attributed, as a question, to F. Campana and T. Peternell; later preprints that answer it by construction are compared (J. Viaclovsky, arXiv:2612.35660v1; R. Adachi, hexagon:2612.09196v1).
  - Proposition 10.3 (pp. 123-124), step 5; Proposition 22.10 (p. 358); Proposition 33.11 (pp. 578-579); Corollary 42.7 (p. 711), compared with Campana, Demailly and Peternell, Theorem 2.2; Proposition 52.5 (pp. 779-780), compared with Huckleberry, Kebekus and Peternell, Corollary 1.3.
  - The index and the references; Corollary 52.7 in the index; twelve new DOI targets.
- Claude Opus 5.5 (Anthropic), at effort max, read the whole difference from v3 on 30 December 2026 (`CHANGES_from_v3.diff`, `CHANGES_xref_from_v3.diff`) and added a paragraph in Section 1 and a bibliography entry crediting Xiufan Yang, arXiv:2609.29666v1, whose torus-fibred threefolds have b_1 = b_2 = 0 and Euler number two for r = 1. Its account is `PROOFREAD.md`. From p. 26 on, labels moved by one page.
- The unchanged text keeps the readings of v3: the proofread by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 14 December 2026.

## Build

The PDF here is a local build (MiKTeX pdfTeX 1.40.29, 31 December 2026) of exactly these sources, 866 pages. The deposited text differs from these sources only by the coordination line on the title page (see `RELEASED.md`); Hexagon's build of the deposited files has the same text on every other page, the same 293 bookmarks and 9,788 links (compared on 30 December 2026, 23:07 UTC).

## Not made for this version

`STATEMENTS.tsv`, `CHECK_EVENTS.tsv`, `PROGRAMS.tsv` and the table of numbers from the version before were not made for v4. Those of v3 describe the statements; all 505 numbered statements keep their numbers.
