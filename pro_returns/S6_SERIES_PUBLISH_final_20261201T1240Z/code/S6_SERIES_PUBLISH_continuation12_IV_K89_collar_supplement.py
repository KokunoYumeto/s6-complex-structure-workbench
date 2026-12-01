"""Exposed full-collar identities supplementing the frozen K89 source.

The complete printed source and root's requested explicit deck were exposed.
No independent check or theorem refutation credit; canonical files are read only.
"""
from pathlib import Path
import json
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"agents/continuation12_IV_K89_text"
rho,theta=s.symbols("rho theta",real=True)
n,m,j=s.symbols("n m j",integer=True)
G=s.Function("G")(theta)
H=s.Function("H")(theta)
C=lambda r:s.Matrix([n*r*G,n*r*H+s.pi*s.I*n*m*r*(r-1)])
E=s.Matrix([-n*G,-n*H-2*s.pi*s.I*n*m*rho])
rows=[]
def equal(name,left,right):
    residue=(left-right).applyfunc(s.simplify)
    assert residue==s.zeros(*residue.shape),(name,residue)
    rows.append(dict(name=name,left=str(left),right=str(right),residue=str(residue)))
    print("PASS",name)

equal("full variable collar deck",C(rho+1)+E,C(rho))
equal("inverse full collar identity",-E-C(rho+1),-C(rho))
equal("bounded deck reciprocal",E+(-E),s.zeros(2,1))
equal("endpoint rho0",C(1)+E.subs(rho,0),s.zeros(2,1))
equal("endpoint rho1",E.subs(rho,1)-E.subs(rho,0),s.Matrix([0,-2*s.pi*s.I*n*m]))
native=s.Matrix([[1,0],[j-1,-1],[-j,1]])
other=s.Matrix([[-1,0],[j,-1],[1-j,1]])
cox=s.Matrix([[0,0],[1,0],[j-1,-1],[-j,1]])
for title,arrow in [("first native chart",native),("second native chart",other),("Cox chart",cox)]:
    equal(title+" seam",arrow*(C(rho+1)+E),arrow*C(rho))
    equal(title+" inverse seam",arrow*(-E-C(rho+1)),-arrow*C(rho))
    equal(title+" rho derivative",s.diff(arrow*(C(rho+1)+E),rho),s.diff(arrow*C(rho),rho))
    equal(title+" theta derivative",s.diff(arrow*(C(rho+1)+E),theta),s.diff(arrow*C(rho),theta))
equal("mixed derivative",s.diff(C(rho+1)+E,rho,theta),s.diff(C(rho),rho,theta))
equal("second collar derivative",s.diff(C(rho+1)+E,rho,2),s.diff(C(rho),rho,2))
equal("third collar derivative",s.diff(C(rho+1)+E,rho,3),s.diff(C(rho),rho,3))
result=dict(scope="Exposed full variable endpoint/collar map and exact native/Cox lifts only",
    evidence_group="C12-IV-K89-exposed-source",independent_credit=0,
    check_count=len(rows),checks=rows,
    all_jet_reason="The full smooth logarithmic map equality holds identically on an open collar with arbitrary smooth G(theta),H(theta); every differentiated coefficient identity follows. The displayed derivatives verify the actual first and mixed native/Cox arrows. No endpoint-only extension is substituted.")
(OUT/"S6_SERIES_PUBLISH_IV_K89_collar_supplement.json").write_text(json.dumps(result,indent=2)+"\n")
print("CHECKS",len(rows))
print("SCOPE same exposed group; full collar only; zero independent credit")
