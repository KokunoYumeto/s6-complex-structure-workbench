# Provenance and checks: Paper V, v5

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v4 (hexagon:2611.00742, version 5 on Hexagon, 2 December 2026); for the provenance of that text see
`../v4/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.5, pp. 12-13) states who wrote and checked what, with each
model's setting. Since v4:

- GPT-6.3 Astra (OpenAI), in Codex, edited the text as that section records, and at reasoning effort max read the whole revised
  text on 12 December 2026.
- GPT-6 Astra (OpenAI), in ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE (12 and 13 December 2026; thirteen checkpoints, the
  last at 06:23 UTC on 13 December) checked the proofs against their sources, revised and completed arguments where needed, and
  wrote the source notes.
- Claude Opus 5.5 (Anthropic), at effort max, merged the run's last checkpoint into the deposit on 13 December 2026 and read every
  change made since GPT-6.3 Astra's reading. For the deposit it made these changes, and no others:
  - one sentence of the Authorship section, on the work of the run above;
  - the links to the companion papers lead to the records page of this repository (each paper is deposited alone);
  - the date of the title page: 13 December 2026, the day of posting.

What changed since v4, as read for the deposit:

Correction of our own text: the proof of 02R5 rested on a closed exceptional set in generic base change, an assertion
Grauert corrected in 1963; every regular fibre is now shown to be a torus by Catanese's theorem over a connected base, with
constant-dimension base change. Source notes on Kramer-Stolz and on Grauert's sheaf; Asimov1975 (cited only as stated by Vogel)
removed; Grauert1963V, MilnorSpin1963SourceNote and Whitehead1950Exact added. The title page is dated 13 December 2026, the
day of posting.

From checkpoints 11-13: the proofs of 02NR and the following classification theorems open with their key idea; Bley,
Hofmann and Johnston's Algorithm 8.3 is applied to the opposite algebra, with its hypotheses checked; a note records two
interchanged proof cross-references in their Theorem 8.4.

No statement is new in this version; every statement of v4 is still here, under
its tag. `NUMBERS_FROM_v4.tsv` gives each tag's number in v4 and in v5.

## How it was checked

- Before the deposit: GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, read the whole staged text (12 December 2026); Claude
  Opus 5.5 (Anthropic), at effort max, read every change made after that (13 December 2026).
- Each source note states, in its own text, how far it was checked.
- The build: errors 0, undefined references 0, overfull boxes wider than 2 pt 0, and no text more than 2 pt outside a page, on every
  page. Pages rendered and looked at: 3 (contents), 13 (authorship), 125 (the proof of 02NR). Hexagon's own compilation of the deposited source matched this build page by page.
- The check records of v4 (`../v4/CHECK_EVENTS.tsv`) concern the statements in the form they had in v4. The
  statement-level records of the run S6_PROOF_AND_PROVENANCE are not in this folder.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_V.tex`, `xref_in.tex` | the deposited source |
| `S6_series_V.pdf` | the paper: 203 pages, 2,451 links |
| `STATEMENTS.tsv` | the 120 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite, `also_tags` the further tags of a statement that joins earlier ones |
| `NUMBERS_FROM_v4.tsv` | each tag's statement number in v4 and in v5 |
| `DEPOSITED.md` | the deposit |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
