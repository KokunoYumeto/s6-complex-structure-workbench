"""State the precise scoped claim for VG03 without revealing its proof."""
from pathlib import Path
import hashlib
ROOT=Path(__file__).resolve().parents[2]
s=r'''# VG03 precise scoped claim

This adds the statement of the assigned factorization and framed-zero claim.
It contains no target proof or suggested proof steps. The target proof remains withheld.

Take the supplied canonical marked sphere members X_i=S^6, their quotient
maps e_i:X_i -> Q_i, and the weighted Hopf maps h_i:Q_i=S^3 -> B=S^2, with
the second base map shifted so that the exceptional values are disjoint.
Prove the exact equality f_i=h_i composed with e_i, including the finite
charts and the cusp replacement, from the current I suppliers.

Give each S^6 its bounding stable tangent framing and its product the
product framing. The scoped zero claim to derive is

  [S^6 x S^6, e_1 x e_2] = 0 in Omega_12^fr(S^3 x S^3).

Define N={(u,v):h_1(u)=h_2(v)} and P={(x,y):f_1(x)=f_2(y)}.
The supplied disjoint exceptional values give the transverse fibre products.
The comparison map is c:P -> N, (x,y) -> (e_1(x),e_2(y)).
Derive the resulting framed null-bordism of (P,c) by the inverse-image map,
with the boundary stable framing exactly the one specified in V E2.8.
The oriented normal two-plane bundle of the fibre-product equation is the
pullback of TB through the first projection. Track the chosen framing
through that comparison and justify its agreement with the given one.

The asphericity, fundamental-group presentation, and complete homology of
N are outside this targeted check. The original cited stable-homotopy and
Pontryagin--Thom primary statements may be read as suppliers. Save your
whole derivation before requesting target-proof release.
'''
p=ROOT/'scratch_checks/gates/VG03/precise_goal.md';p.write_text(s)
print(len(s.splitlines()),hashlib.sha256(s.encode()).hexdigest())
