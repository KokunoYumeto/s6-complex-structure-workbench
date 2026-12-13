# Provenance and checks: Paper I, v3

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v2 (hexagon:2611.00851, version 4 on Hexagon, 2 December 2026); for the provenance of that text see
`../v2/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.5, p. 18) states who wrote and checked what, with each
model's setting. Since v2:

- GPT-6.3 Astra (OpenAI), in Codex, edited the text as that section records, and at reasoning effort max read the whole revised
  text on 12 December 2026.
- GPT-6 Astra (OpenAI), in ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE (12 and 13 December 2026; thirteen checkpoints, the
  last at 06:23 UTC on 13 December) checked the proofs against their sources, revised and completed arguments where needed, and
  wrote Appendix C (tags IE01 to IE20).
- Claude Opus 5.5 (Anthropic), at effort max, merged the run's last checkpoint into the deposit on 13 December 2026 and read every
  change made since GPT-6.3 Astra's reading. For the deposit it made these changes, and no others:
  - one sentence of the Authorship section, on the work of the run above;
  - the links to the companion papers lead to the records page of this repository (each paper is deposited alone);
  - the date of the title page: 13 December 2026, the day of posting;
  - two sentences of the paragraph on the open 3-primary target for row 11 no longer describe the state of the work: "There is an exact small comparison curve" and "are not joined here".

What changed since v2, as read for the deposit:

Corrections of our own text: the rank-two regulator, now $4\widehat h(P)\widehat h(Q)-\langle P,Q\rangle^2$ with
$\langle P,Q\rangle=\widehat h(P+Q)-\widehat h(P)-\widehat h(Q)$ (the printed formula mixed two normalizations of the pairing);
the global height decomposition now covers the torsion points of the order-four and order-six fibres (DeMarco et al.'s normalized
local decomposition), where iterated doubling alone reaches the origin; the 01Q7/01Q9 passage no longer prints the same credit twice,
and the inverse lift reverses both translation and multiplier. New proofs: the completeness of the list of rational CM fibres
(Stark's bound and Gauss's order class-number formula); the eleven finite height constants from the tangent at the marked point;
2-isogeny descent tables with witnesses for the first five ranks; cubic descent for the last six (IA29), the rank-two bases (IA30),
the level-forty period formula (IA31) and the triviality of the two-primary Tate-Shafarevich groups (IA32); a certified bisection
in place of an unprinted numerical root. The p-part of the leading-term formula is now stated as resting on Castella's Theorem A
(the source-proof dependency is recorded as open), with the descent from K to Q through Milne. Several self-contained re-proofs of
published results are replaced by exact citations (Du-Guo-Kusakabe-Xie, Theorem 1.4 and Sections 6-7; de Jong's projection formula;
Abate-Bracci-Suwa-Tovena; Theorem 10.5(b) of the six-sphere manuscript; Popovici-Ugarte, Theorem 4.5; Manetti, Lemma 1; Fujiki,
Theorem 1.1; Kamenova). Source notes IE01 onward (Section "Source notes"). The title page is dated 13 December 2026, the day
of posting.

From checkpoints 11-13: new Lemma IA33, the conductor-256 comparison curve $y^2=x^3-2x$ of analytic rank one, by an exact
coefficient table, the Fricke test at $\tau=i/16$ and a certified first derivative (both numbers recomputed here: $C\approx-1.28192$,
$L'(E_0,1)\approx1.34213$); Proposition 0015 now proves $\Sha(E/\Q)=0$ by Miller's Theorem 1.2 (conductor 40, analytic rank zero,
exact quotient one); the outline of 0014 leads with the denominator bound; a paragraph states the remaining 3-primary target for row 11
as open, with the local matching of the two CM characters at 3 verified and the missing transfer named; source notes IE16 (extended,
Wan-Xiang-Xu Section 3), IE17 (the sign of $c_6$ in Miller's article, with the 66b1 test), IE18 (Fan-Wan's local conventions), IE19
(Jia) and IE20 (Johnson-Leung-Kings's equivariant perfectness claim, with the $C_3$ counterexample); three bibliography entries. In
the open-target paragraph two phrases describing work in progress were made static ("There is an exact small comparison curve";
"are not joined here").

26 statements are new in this version (E050, IA29, IA30, IA32, IA33, IA31, IE01, IE02, IE03, IE04, IE05, IE06, IE07, IE08, IE09, IE10, IE11, IE12, IE13, IE14, IE15, IE16, IE17, IE18, IE19, IE20); every statement of v2 is still here, under
its tag. `NUMBERS_FROM_v2.tsv` gives each tag's number in v2 and in v3.

## How it was checked

- Before the deposit: GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, read the whole staged text (12 December 2026); Claude
  Opus 5.5 (Anthropic), at effort max, read every change made after that (13 December 2026). It recomputed the two certified numbers of Lemma 25.20 ($C\approx-1.28192$ and $L'(E_0,1)\approx1.34213$, each inside the interval the lemma states), checked the coefficient table, and checked the arithmetic of Remark C.17 (the invariants $b_2,b_4,b_6,c_4,c_6,\Delta$ of the curve 66b1).
- Each source note states, in its own text, how far it was checked.
- The build: errors 0, undefined references 0, overfull boxes wider than 2 pt 0, and no text more than 2 pt outside a page, on every
  page. Pages rendered and looked at: 18 (authorship), 331 (Lemma 25.20, the comparison curve), 386 (source notes IE18 to IE20). Hexagon's own compilation of the deposited source matched this build page by page.
- The check records of v2 (`../v2/CHECK_EVENTS.tsv`) concern the statements in the form they had in v2. The
  statement-level records of the run S6_PROOF_AND_PROVENANCE are not in this folder.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_I.tex`, `xref_in.tex` | the deposited source |
| `S6_series_I.pdf` | the paper: 418 pages, 4,043 links |
| `STATEMENTS.tsv` | the 359 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite, `also_tags` the further tags of a statement that joins earlier ones |
| `NUMBERS_FROM_v2.tsv` | each tag's statement number in v2 and in v3 |
| `DEPOSITED.md` | the deposit |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
