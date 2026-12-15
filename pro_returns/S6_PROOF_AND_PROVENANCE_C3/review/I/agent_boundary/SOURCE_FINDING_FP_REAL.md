# Fujiki–Pontecorvo: parabolic real structures

Checked independently by two model readers using GPT-6 Astra (OpenAI), ChatGPT Pro mode: `i_boundary_challenge` and `root`, 2026-12-12. No human review is recorded. Root visually read Nakamura pp.395–396 and Fujiki–Pontecorvo p.24, then read pp.25 and 52; independently checked the exact modular obstruction; and challenged sufficiency for negative real parameters when the second Betti number is even. Nakamura (1.3) resolves the latter challenge because its coefficients are integral powers of \(d=t^n\), not powers of a chosen real root \(t\). It is not used to change the proof of 030X.

## Source and quantifiers actually read

Akira Fujiki and Massimiliano Pontecorvo, *Anti-self-dual bihermitian structures on Inoue surfaces*, Journal of Differential Geometry **85** (2010), 15–71, Section 3.6 and Lemma 3.7, p.24, with the proof continuing on p.25.

The journal reading copy is at
https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/834-JDG-85-1-A2-fujiki.pdf
and has SHA-256 `83bebf4558568c1c779cada41f6a192e22f689dc105ae0583bdab4b81d788773`.

Section 3.6 explicitly parametrizes the parabolic surfaces of a fixed positive second Betti number by the complex punctured unit disc, writes an arbitrary member as \(S_d\), and identifies the contractive multiplier of the unique elliptic curve's infinite cyclic cover with \(d\). There is no restriction to a real subfamily in that paragraph. The printed inequality for this complex multiplier omits its modulus. Lemma 3.7 then asserts a real structure for every parabolic surface, as well as for the hyperbolic and half-Inoue cases. The proof says the local coordinate conjugations commute with the deck map. Its parabolic deck coefficients need not be real.

The original parameter construction has been checked directly in Iku Nakamura, *On surfaces of class VII\(_0\) with curves*, Inventiones Mathematicae **78** (1984), 393–443, Section 1, (1.1), p.395 and (1.2)–(1.3), p.396. These printed pages were visually read from the Göttingen journal scan, not inferred from a search snippet. In (1.1), \(0<|t|<1\) is the stated condition and the chart containing the elliptic axis has deck transformation
\[
(w,x)\longmapsto(tw,wx).
\]
For second Betti number one its quotient has elliptic curve \(\mathbb C^*/t^{\mathbb Z}\). The source also directly gives the square \(-1\). Formula (1.3) gives the analogous normal form for higher second Betti number, with parameter \(d=t^n\).

Stable scan locator:
https://resolver.sub.uni-goettingen.de/purl?PPN356556735_0078

Actual page-image URLs and hashes:

- Printed p.395, leaf 401: https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN356556735_0078:00000401/full/1800,/0/default.jpg ; SHA-256 `70799299833785d306e89d2e6faa265955e1251eaf36184a56768dc0135a3ee1`.
- Printed p.396, leaf 402: https://gdz.p.sub.uni-goettingen.de/iiif/image/gdz:PPN356556735_0078:00000402/full/1800,/0/default.jpg ; SHA-256 `cd0315e808839dc6aeefceebe24eecf4b8c90392fa0fd8d5f8de7e96582252bb`.

## Explicit counterexample

Set
\[
\tau=\frac13+2i,\qquad d=e^{2\pi i\tau}.
\]
Then \(0<|d|=e^{-4\pi}<1\), so Nakamura's construction gives a parabolic Inoue surface \(S_d\) with second Betti number one. Its unique elliptic curve is
\[
E_d=\mathbb C^*/d^{\mathbb Z}
\simeq\mathbb C/(\mathbb Z+\tau\mathbb Z).
\]
An antiholomorphic automorphism of \(S_d\) would preserve this unique elliptic curve. Hence it would give a holomorphic isomorphism between the elliptic curves with upper-half-plane parameters \(\tau\) and \(-\bar\tau\). Such an isomorphism requires integers \(a,b,c,e\) with \(ae-bc=1\) and
\[
-\bar\tau=\frac{a\tau+b}{c\tau+e}.
\]
Equality of imaginary parts gives \(|c\tau+e|^2=1\). If \(c\ne0\), then \(|c\tau+e|^2\ge4c^2>1\). Thus \(c=0\), \(e=\pm1\), \(a=e\), and the transformation is translation by an integer. But
\[
-\bar\tau-\tau=-\frac23\notin\mathbb Z.
\]
This is a contradiction. The surface has no antiholomorphic automorphism, and in particular no real structure. The argument is exact and uses no numerical value of the modular invariant.

## Corrected parabolic scope

In the normal form of Section 3.6, a parabolic Inoue surface admits an antiholomorphic automorphism exactly when its contractive parameter \(d\) is real; in that case the coordinate conjugations give an involution.

For necessity, lift an antiholomorphic automorphism to the universal cover. It preserves the preimage \(\widetilde E\simeq\mathbb C^*\) of the unique elliptic curve and conjugates a deck generator to itself or its inverse. Every antiholomorphic automorphism of \(\mathbb C^*\) has the form
\[
w\longmapsto A\bar w^\epsilon,\qquad
A\in\mathbb C^*,\quad\epsilon\in\{1,-1\}.
\]
If the induced automorphism of the deck group has sign \(\eta\in\{1,-1\}\), compatibility gives
\[
\bar d^\epsilon=d^\eta.
\]
Since \(0<|d|<1\), absolute values force \(\epsilon=\eta\), and hence \(\bar d=d\).

For sufficiency, Nakamura's (1.3) writes the deck map on the axis chart as
\[
(w,x)\longmapsto(dw,w^n x)
\]
and on the rational charts with coefficients integral powers of \(d\). All chart transitions have real Laurent-monomial coefficients. For real nonzero \(d\), coordinate conjugation therefore respects both the gluing and the deck transformation and descends to an antiholomorphic involution. This includes negative real \(d\).

The hyperbolic and half-Inoue parts of Fujiki–Pontecorvo Lemma 3.7 are not refuted by this argument. The negative self-square \(E^2=-m\), the configuration statements used in 030X and that paper's puncture/outer-boundary arguments are unaffected. A text search of the current Paper I finds no use of Lemma 3.7 in its real-structure section or elsewhere. Fujiki–Pontecorvo's later deformation and metric theorems have not been comprehensively re-audited here; no claim that they fail follows from this local finding. The source's Theorem 7.7 states a family of parabolic examples, not all complex parameters, and must be treated separately from the incorrect universal Lemma 3.7.

## Editorial disposition

The correction appears once in Paper I's Source notes as Proposition IE01, label `I:parabolic-real-structures`, together with the exact source locators, the independent modular counterexample, the scope of what remains unchanged, and the actual two-reader model-check status. The section begins with the prompt's required “About these errata” paragraph. The use in 030X needs only the corrected square locator; no real-structure detour has been inserted in that proof.
