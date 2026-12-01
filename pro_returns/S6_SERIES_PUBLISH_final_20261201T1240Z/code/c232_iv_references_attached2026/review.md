# Attached-2026 primary-source recovery review — 1 December 2026

## Scope and evidence

The recovered original inventory has **43 associations across eight keys**. Each association now has its exact original inventory fields and 1-based `use_id` in `comparisons.json`. The added Wang local-map citation is recorded separately, so the resulting census has **44 associations** without changing the original 43/162 denominators. The review includes **59 actual complete 140-dpi primary page images**, recorded individually in `primary_page_reads.tsv`. These are selected primary passages and titles; no complete-primary-paper reading is claimed.

The fixed receiving source is CP225 SHA256 `3560fc18577365f417091be3e8147057f7aa4b7fff056cd599172a7055791467`. The current receiving proof/sign review used IV SHA256 `f19c12e9f50032b55b2d408ce6a55415bf8da1c4c1156a8d63c7bf535433f60b`. Root admitted all fourteen literal proposals; all fourteen new spans are present in source `4d59b022b1887a8d3db6b514476360e4ec72db05fc68b39e0e2a88404dd8ded6`.

The primary files, recompiled PDFs and images remain outside the returned manuscript tree, under `scratch_checks/iv_recovery_primary/attached2026`. Their exact identities and actual read pages are in the comparison and page-reading tables. The seven source packages were compiled unchanged. Three required recovered rendering support; those actual build attempts and successful three-pass retries are preserved in `primary_builds.json`. The AC source is the supplied original PDF.

| Primary key | Original uses | Actual complete primary images |
|---|---:|---|
| AC26 | 8 | 1, 41, 50, 82, 83 |
| Engel2026 | 26 | 1, 3, 4, 5, 6, 7, 8, 10, 11, 22, 23, 24 |
| Wang2026 | 1 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 |
| Yang2026 | 1 | 1, 40, 41 |
| LiuRollenske2026 | 1 | 1, 3, 4, 5, 6, 7, 8, 9, 10 |
| Viaclovsky2026Two | 1 | 1, 3, 4, 5, 6, 7, 8 |
| Viaclovsky2026Combs | 3 | 1, 24, 25, 26 |
| Viaclovsky2026Log | 2 | 1, 4, 5, 6 |

## Exact mathematical corrections

### F18: the suspension covers minus twice the marked point

The Viaclovsky two-parameter source, Lemmas 2.1–2.2 and equation (2.8), and the Liu–Rollenske source, Proposition 2.1 and equation (2.3), agree on the actual map. A Hom section at p has fibre map `M_(p+2P) -> M_p`. Writing its coefficient in the specified local frames as a(p), the suspension is

`(p,z) -> (p-2P, lambda*a(p-2P)*z)`.

Its inverse is

`(p,z) -> (p+2P, z/(lambda*a(p)))`.

The original F18 statement and two table rows printed `+2P`. The admitted literal correction prints `-2P` and retains the actual coefficient and inverse map. The complete receiving F18 statement/proof and actual primary pages were read before this correction. `check_f18_sign.py` freshly computes the two source points/doubles, generic translation maps and their inverses, and the affected page values. The degree-four page has chi=1, signature=-8, height=2 and line-square=-2 as printed. The Liu–Rollenske generic horizontal-frame coefficient computation does not claim a new calculation of the complete vertical divisor.

### F21: one page-line phrase reversed the constructed suspension

The complete F21 statement/proof and complete F23 proof were read. F21 explicitly constructs the contraction covering `-Q`, the I7 period with `q^(-4)`, and the mapping torus of `-Q`; F23 uses the logarithm of `-Q`. Only the later page-line phrase said `Q=2G`. The admitted phrase is `-Q=-2G`.

`check_f21_sign.py` freshly verifies the source equation/discriminant, G, 2G, 7G, generic translations by ±Q and their inverse compositions, and the determinant-one period change taking valuation `(7,-4)` to `(1,0)`. It recomputes the affected page values: Euler number 36, chi=3, signature=-24, height=14, R.O=4, line-square=-14, relative p1=-72 and index=4. It does not rerun or claim the unrelated global Todd–Coxeter or Leray computations. The initial local program attempt used an overly strict expanded-versus-factored structural comparison; the final exact polynomial-difference assertion passes. That program correction is not a manuscript mathematical finding.

Root owns one narrow refutation event for each old sign claim. This handoff does not duplicate those events.

## Citation scope and D17 disposition

Engel's complete Remark 8.5 gives the quotient/fill/log construction mechanism and leaves the range of resulting six-manifolds open. K10's source section/rationality and topology conclusions are supplied by K10's displayed calculations. The admitted first-sentence correction attributes those results accordingly. The actual K10 statement, cited paragraph and relevant source/line/filling/topology calculations were read; this primary event does not claim a new reading of the whole long K10 proof.

The new exact locators cover Engel C3.12 (Remark 8.3, pp.22–23), B6.11 (Lemma 2.1, pp.3–4), and K20 (Construction 3.5/Lemma 3.6, pp.10–11); AC F7 (Proposition 9.24/Remarks 9.25–9.26, pp.82–83); AC F11 (the reference family, p.1); and Viaclovsky Log F17 (Theorem 1.1 p.1/Proposition 2.3 pp.5–6). F18 now gives separate precise locators for its two primaries, including the actual Hom-lift equations and finite-cap data. Hidden statement-record locators were corrected with their visible counterparts where they occurred twice.

Wang's Lemma 2.6 and Proposition 2.7, pp.4–5, already give the exact local periods and primitive coordinate change `x=v, y=v²/z` used by F20. The admitted new local citation credits that input. F20's actual isotropy, component-supported page and closing/return calculation remains. The full relevant Wang global proof on pp.9–15 was also read against the existing theorem citation.

Each original receiving association has a bounded D17 disposition in `comparisons.json`. The reviewed paragraphs use the primary constructions for their actual source, line, cap, quotient or return calculations. No avoidable second complete primary statement/proof was demonstrated in those scopes. No source was removed and no new wholesale proof expansion was proposed. The original source-transport paragraphs retain their actual maps, coefficients and inverses.

## Bibliography and edition limits

All eight titles and the available printed bylines were checked in the attached material. AC's first page has no byline; Engel's primary reference list p.24 also prints the Claude/Alpöge attribution. The AC optional natbib label now uses the surname Alpöge while preserving the printed full byline and manuscript entry.

The supplied arXiv version pins are retained: Engel v1, Wang v2, Yang v1, Liu–Rollenske v2, and all three Viaclovsky sources v1. The actual attached source bytes and read passages are verified. The attached archive metadata alone does not newly certify those online version identifiers or current publication status. No journal/DOI or later edition is invented. Engel's unchanged source uses `\today`; its newly rendered December1 date is a build-time date, not a new edition. These limits are explicit for each key in `comparisons.json`.

## Cross-paper sign uses

`cross_paper_sign_audit.json` gives the five actual current source identities, named F18/source-key search results, and the exact source paragraphs read. The II deformation, LR lift and OS47/LR source isomorphism already use `-2P` or carry `-2G` to `-2P` by the displayed inverse coordinate maps. IV K74 and corrected K36 transport the same source, line and coefficient. F25's actual F18/F21 compression and page-line applications preserve their source maps and page values. No further receiver edit was needed in these paragraphs.

The positive `2G` matrix in F36 is retained because its proof explicitly passes to the inverse contracting matrices and gives the mapping-torus diffeomorphism `[p,t] -> [p,-t]`, its inverse and chain matrices. The sign comparison is thereby expressed by an actual map. Zero named F18/source-key matches in I/III/V is a bounded search result only, not a claim that those complete papers were freshly reread here.

## Event handoff

`CHECK_EVENTS.tsv` contains **11 events**: eight exposed primary/receiving comparisons, one exposed complete F21 proof/sign recheck, and two fresh bounded computations. Each event has exactly one actual receiving statement ID, with other receivers in its outcome/comparison record. Every event names GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited effort setting not separately exposed. No independent-proof, before-reading targeted-proof, full-primary-paper or manuscript-page-image credit is added. Root may now merge these scoped events and freeze the mathematical-event counts.
