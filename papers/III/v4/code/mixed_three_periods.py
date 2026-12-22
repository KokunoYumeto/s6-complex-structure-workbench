#!/usr/bin/env python3
"""Theorem 23.4. Compare the Tate calculation and the integral maps.

Evaluate the two supports on the same triangles. For each odd prime,
compare the normal weights after the common change of generator.
"""
from pathlib import Path
from itertools import product
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd
import json
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form

W=Path(__file__).resolve().parents[1]
table_path=W/"computations/inputs/mixed_three.json"
tate_path=W/"computations/inputs/manifolds_three_mixed_AH.json"
table=json.loads(table_path.read_bytes())["patterns"]
tate=json.loads(tate_path.read_bytes())
key=lambda r:(r["OS"],r["profile"],r["a"],r["b"],r["zero"])
tate_key=lambda r:(r["entry"],r["profile"],r["a"],r["b"],r["zero_index"])
by_key={}
for r in table:
    if key(r) in by_key:
        assert [x["T"] for x in r["locals"]]==[x["T"] for x in by_key[key(r)]["locals"]]
    by_key[key(r)]=r
tate_rows={tuple(r["key"]):r for r in tate["rows"]}
assert set(by_key)==set(tate_rows) and len(by_key)==12 and len(table)==14
tate_patterns={(tate_key(r),tuple((i,"F" if c=="log" else "O") for i,c in r["additive_choices"])) for r in tate["patterns"]}
table_patterns={(key(r),tuple((int(i),c) for i,c in r["options"].items())) for r in table}
assert tate_patterns==table_patterns
x,y,j=S.symbols("x y j",integer=True)
I4=S.eye(4); E3=I4[:,:3]; semis=0; adapted=0; finite=[]; constant_test=[]; unit_test=[]
print("START",datetime.now(timezone.utc).isoformat())
print("TABLE_SHA256",sha256(table_path.read_bytes()).hexdigest())
print("TATE_SHA256",sha256(tate_path.read_bytes()).hexdigest())
for K,r in sorted(by_key.items()):
    a,b,c=r["a"],r["b"],r["c"]
    tate_row=tate_rows[K]; Om=S.diag(a*S.Matrix([[0,1],[-1,0]]),S.Matrix([[0,-b],[b,0]]))
    primes=list(S.factorint(c)); angular=[]; images=[]; fixed={p:[] for p in primes}
    Q=lambda v:int(a*(v[0]+v[1]+v[0]*v[1]))%2
    print("\nROW",K,"c",c)
    for loc in r["locals"]:
        T=S.Matrix(loc["T"]); assert T.T*Om*T==Om
        images.append(T-I4)
        if c%2==0:
            assert a%2 and b%4==2
            for v in product((0,1),repeat=4):
                assert Q(T*S.Matrix(v))==Q(v); semis+=1
        if "nu" not in loc:
            continue
        i,n,kap=loc["site"],loc["nu"],loc["kappa"]; rr=-kap
        u,v=S.Matrix(loc["u"]),S.Matrix(loc["v"])
        B=S.Matrix.hstack(S.Matrix([*u,0,0]),S.Matrix([*v,0,0]),I4[:,2],I4[:,3])
        rho=T[2,3]; P=S.Matrix([[n,-b*rr],[a*rr,rho]])
        model=I4.copy();model[0,1]=n;model[2,1]=a*rr;model[0,3]=-b*rr;model[2,3]=rho
        assert B.det()==1 and B.inv()*T*B==model;adapted+=1
        H=S.Matrix(loc["H"])
        angular.append(H[:,[0,2]] if i==r["zero"] else H[:,0])
        if i==r["zero"]:
            assert P.det()==1
            psi=-a*rho*x*x-2*a*b*rr*x*y+b*n*y*y+a*x
            assert S.expand(psi.subs({x:x+n,y:y+a*rr},simultaneous=True)-psi)==-2*a*x
            assert S.expand(psi.subs({x:x-b*rr,y:y+rho},simultaneous=True)-psi)==2*b*y+b*rho-a*b*rr
            slopes=S.Poly(S.expand(psi.subs(y,y+1)-psi),x,y).coeffs()
            for p in primes:
                if p==2:
                    assert n%2 and rho%2 and b*n//2%2==1
                    assert all(S.denom((psi/2).subs({x:xx,y:yy}))==1 for xx,yy in product((0,1),repeat=2))
                else:
                    assert all(int(vv)%p==0 for vv in slopes)
                    assert a*(rho-b*rr)%p
            C=S.Matrix(loc["C"]); Kv=S.Matrix(loc["K"])
            X,Y=C*S.Matrix([x,y])
            pull=psi.subs({x:X,y:Y},simultaneous=True)
            assert S.expand(pull+(S.Matrix([[x,y]])*Kv*S.Matrix([x,y]))[0]-a*X)==0
            degree=a*(n-b*kap)
            exps=next(z for z in tate_row["local"] if z["site"]==i)
            assert tate_row["nu"]==n and tate_row["kappa"]==kap
            assert 2*degree==exps["doubled_degree"]
            assert exps["doubled_endpoint_exponents"]==[
                int((slope*S.Matrix([-b*kap,n]))[0])
                for slope in (S.Matrix([[Kv[0,0],Kv[1,1]]]),
                              S.Matrix([[2*Kv[0,1]-Kv[0,0],Kv[1,1]]]))]
            if c%2==0:
                assert tate_row["primary"]["2"]["mod2_cube"]==r["t"]==(1+kap)%2
            print(" CUSP",{"nu":n,"kappa":kap,"degree":degree,
                          "character":r["t"] if c%2==0 else None,
                          "period_pullback":C.tolist(),"period_inverse":C.inv().tolist()})
        else:
            assert P.det()==0
            U=hermite_normal_form(P); assert U.shape==(2,1)
            u1,u2=map(int,U)
            if u1<0:u1,u2=-u1,-u2
            alpha=n//u1; beta=-b*rr//u1
            assert gcd(u1,u2)==1 and gcd(alpha,beta)==1 and a*u1%alpha==0
            assert P==S.Matrix([[alpha*u1,beta*u1],[alpha*u2,beta*u2]])
            psi=-S.Rational(a*u1,alpha)*j*(j-alpha)
            assert S.expand(psi.subs(j,j+alpha)-psi)==-2*a*u1*j
            assert S.expand(psi.subs(j,j+beta)-psi)==2*b*u2*j+b*rho-a*b*rr
            if c%2==0:
                assert alpha%2 or (a*u1//alpha)%2==0
                assert all(S.denom((psi/2).subs(j,jj))==1 for jj in range(4))
            for p in primes:
                if u1%p:continue
                assert n==p and alpha==1 and gcd(a*rr,p)==1
                assert S.expand(psi+a*p*j*(j-1))==0
                fixed[p].append(i)
                w=pow(a*rr,-1,p)
                if p!=2:
                    co=tate_row["primary"][str(p)]
                    normal=w*pow(r["nu"],-1,p)%p
                    curve=(normal*normal-1)*pow(2,-1,p)%p
                    assert w==co["normal_weight"] and normal==co["normalized_weight"]
                    assert curve==co["curve_P"]
                    assert curve*a*r["nu"]%p==co["fibre_P"]==r["P"+str(p)]
                    print(" ODD",{"p":p,"w":w,"nu":r["nu"],"curve":curve,"fibre":co["fibre_P"]})
    assert hermite_normal_form(S.Matrix.hstack(*angular))==E3
    assert hermite_normal_form(S.Matrix.hstack(*images))==E3
    assert all(len(vv)==1 for vv in fixed.values())
    assert {str(p):vv[0] for p,vv in fixed.items()}==tate_row["fixed_elliptic_sites"]
    if c%2==0 and r["t"]!=1:
        constant_test.append(K)
    if c%5==0:
        w=tate_row["primary"]["5"]["normal_weight"]
        if (w*w%5!=1)!=bool(r["P5"]):
            unit_test.append(K)
    print(" PERIODS AND PRIMARY COEFFICIENTS AGREE")
for r in table:
    for loc in r["locals"]:
        if loc.get("option")=="F":
            assert loc["ell"][3][0]==1
            coeff=r["b"]//loc["q"]; assert coeff%r["c"]==0 and r["b"]%r["c"]==0
            finite.append({"key":list(key(r)),"site":loc["site"],"q":loc["q"],"fibre_coefficient":coeff})
assert semis==tate["semicharacter_checks"]==464
assert adapted==tate["adapted_matrix_checks"]==52
assert finite==tate["finite_normal_checks"]
constant_rows=[r["number"] for r in table if key(r) in constant_test]
unit_rows=[r["number"] for r in table if key(r) in unit_test]
assert constant_rows==[1,2,5,14] and unit_rows==[6,7,10]
print("FINITE_NORMALS",finite)
print("COUNTS",{"patterns":len(table),"marked_rows":len(by_key),"semicharacters":semis,"adapted":adapted})
print("ROWS WITH INVOLUTION CHARACTER ZERO",constant_rows)
print("ROWS WHERE THE PHYSICAL UNIT SQUARE TEST DIFFERS",unit_rows)
print("COMPLETE",datetime.now(timezone.utc).isoformat())
print("PASS all marked rows and the fourteen patterns of Theorem 23.4.")
