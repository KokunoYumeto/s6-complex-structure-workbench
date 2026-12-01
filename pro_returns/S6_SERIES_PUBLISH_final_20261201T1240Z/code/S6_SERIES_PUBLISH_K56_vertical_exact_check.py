#!/usr/bin/env python3
"""Exact algebra for the marked K56 adjacent-fan application.

The source, full collar extension and physical initial sign are proved in
the mathematical source.  These checks verify the displayed algebra at
those inputs and do not certify that geometry or an independent proof gate.
"""
import json
import sympy as S
from sympy.combinatorics.free_groups import free_group

checks = []
groups = []


def ck(name, expression):
    entries = list(expression) if isinstance(expression, S.MatrixBase) else [expression]
    assert all(S.simplify(value) == 0 for value in entries), (name, expression)
    checks.append(name)


def group(name, start):
    groups.append({'group': name, 'checks': len(checks)-start})


def main():
    n, a, b, m, r, s = S.symbols('n a b m r s', integer=True)
    K, G, A, E, q, Z, V, c = S.symbols('K G A E q Z V c', nonzero=True)
    start = len(checks)
    forward = lambda k,g,x,e: (k*g,g,x*e/(k*g),e/g)
    inverse = lambda k,g,x,e: (k/g,g,x*k/(e*g),e*g)
    for i, value in enumerate(inverse(*forward(K,G,A,E))):
        ck('unit inverse after forward '+str(i), value-(K,G,A,E)[i])
    for i, value in enumerate(forward(*inverse(K,G,A,E))):
        ck('unit forward after inverse '+str(i), value-(K,G,A,E)[i])
    J = lambda z,v: (z,v/z)
    Ji = lambda z,v: (z,z*v)
    H = lambda z,v: (q*K*z,A*v)
    B = lambda z,v: (G*z,q*E*v)
    kp,gp,ap,ep = forward(K,G,A,E)
    for i,value in enumerate(J(*H(*B(*Ji(Z,V))))):
        ck('adjacent h conjugation '+str(i), value-(q*kp*Z,ap*V)[i])
    for i,value in enumerate(J(*B(*Ji(Z,V)))):
        ck('adjacent B conjugation '+str(i), value-(gp*Z,q*ep*V)[i])
    for i,value in enumerate(Ji(*J(Z,V))):
        ck('character inverse '+str(i),value-(Z,V)[i])
    group('Full four-unit and period/character inverses', start)

    start = len(checks)
    P = S.Matrix([[1,0],[n,1]])
    R = S.Matrix([[1,0],[-n,1]])
    ck('basis inverse left',R*P-S.eye(2));ck('basis inverse right',P*R-S.eye(2))
    label = S.Matrix([[1,0],[-1,1]])
    ck('adjacent deck inverse',label.inv()*label-S.eye(2))
    ck('old deck recovered',label.inv()*S.Matrix([a,b-a])-S.Matrix([a,b]))
    zero=S.Matrix([0,0]);w=S.Matrix([0,1]);v=S.Matrix([1,n]);vp=S.Matrix([1,n+1])
    ck('new diagonal endpoint',v+w-vp)
    for i,(actual,target) in enumerate(zip([vp-w,w-w,vp+w-w],[v,zero,vp])):
        ck('translated second triangle vertex '+str(i),actual-target)
    vm=S.Matrix([1,n-1]);ck('inverse diagonal endpoint',v-w-vm)
    ck('inverse fan triangle endpoint',vm+w-v)
    group('Integral labels and both exact adjacent triangulations', start)

    start = len(checks)
    z0,n0,n1=S.symbols('z0 n0 n1')
    u,vv,ww=S.symbols('u vv ww')
    native=lambda u,vv,ww:(E*vv,G*ww,u/(G*E))
    native_inverse=lambda z0,n0,n1:(G*E*n1,z0/E,n0/G)
    for i,value in enumerate(native_inverse(*native(u,vv,ww))):
        ck('full native chart inverse '+str(i),value-(u,vv,ww)[i])
    for i,value in enumerate(native(*native_inverse(z0,n0,n1))):
        ck('full native chart forward '+str(i),value-(z0,n0,n1)[i])
    zz,nn0,nn1=native(u,vv,ww)
    ck('full native physical height',zz*nn0*nn1-u*vv*ww)
    ck('line attachment inverse',Z**(-n)*c**(-1)*(c*Z**n*V)-V)
    ck('adjacent line/cap square',c*Z**(n+1)*(V/Z)-c*Z**n*V)
    ck('inverse adjacent line/cap square',Z*(Z**(-n-1)/c)*V-Z**(-n)*V/c)
    ck('pulled-back norm vector identity',Z**(n+1)*(V/Z)-Z**n*V)
    group('Native chart, full line coefficient and cap-square algebra', start)

    start = len(checks)
    for edge,weights,tangent,difference in [('C1',(0,1,-1,0),1,-1),('C2',(0,-1,0,1),-1,-1)]:
        a0,a1,c0,c1=weights
        ck(edge+' tangent weight',a1-a0-tangent)
        ck(edge+' first normal weight',a0+c0-S.Rational(-tangent+difference,2))
        ck(edge+' second normal weight',a0+c1-S.Rational(-tangent-difference,2))
        ck(edge+' total Cox weight',sum(weights))
    reset=lambda m,r,s:(m+2*r,-r,s+r)
    for i,value in enumerate(reset(*reset(m,r,s))):
        ck('reset involution '+str(i),value-(m,r,s)[i])
    for edge,before,after in [
        ('C2',(6*n-6,-6*n,s),(-6*(n+1),6*(n+1)-6,s-6*n)),
        ('C1',(-6*n,6*n-6,s),(6*(n-1)-6,-6*(n-1),s+6*(n-1)))]:
        for i,value in enumerate(reset(*before)):
            ck(edge+' full target triple '+str(i),value-after[i])
    group('Physical Cox weights and both reset target triples', start)

    start = len(checks)
    F,minus0,minus1,plus0,plus1,T,U,Dm,Dp = free_group('minus0 minus1 plus0 plus1 T U Dm Dp')
    g0=plus0**-1*T*minus0;g1=plus1**-1*T*minus1
    gi0=minus0**-1*T**-1*plus0;gi1=minus1**-1*T**-1*plus1
    cm=minus0**-1*minus1;cp=plus0**-1*plus1
    words=[('full comparison inverse',g0*gi0),('full inverse comparison',gi0*g0),
           ('full endpoint collar square',g0*cm*(cp*g1)**-1),
           ('full inverse endpoint square',gi0*cp*(cm*gi1)**-1),
           ('translated full inverse',(Dp*g0*Dm**-1)*(Dm*gi0*Dp**-1))]
    for name,word in words:
        assert word==F.identity,(name,word);checks.append(name)
    group('Ordered full-germ inverse and seam composition identities', start)

    start=len(checks)
    physical=-1-3*n*(n-1);historical=1-3*n*(n-1)
    ck('independent physical initial input',physical.subs(n,0)+1)
    ck('positive integer recurrence',physical.subs(n,n+1)-physical+6*n)
    ck('negative integer recurrence',physical.subs(n,n-1)-physical-6*(n-1))
    ck('period for every integer',physical.subs(n,n+28)-physical-28*(-6*n-81))
    ck('reflection for every integer',physical.subs(n,1-n)-physical)
    ck('historical to physical formal constant shift',historical-2-physical)
    ck('physical to historical inverse formal shift',physical+2-historical)
    rows=[int(physical.subs(n,k))%28 for k in range(28)]
    expected=[27,27,21,9,19,23,21,13,27,7,9,5,23,7,13]
    assert rows[:15]==expected;checks.append('complete first fifteen exact residues')
    for residue in range(15,28):
        assert 2<=29-residue<=14 and rows[residue]==rows[29-residue]
    checks.append('all remaining residues by exact reflection and period')
    assert sorted(set(rows))==[5,7,9,13,19,21,23,27]
    checks.append('complete residue image')
    group('All-integer recurrence, complete residues and typed historical shift', start)
    print(json.dumps({'status':'PASS','checks_count':len(checks),'groups':groups,
        'checks':checks,'physical_formula':'-1-3n(n-1) mod28','residues':sorted(set(rows)),
        'scope':'Exact algebra at the full source/line/cap, collar and physical initial inputs proved in the mathematical source. The historical +1 to physical -1 constant shift is arithmetic only; no source geometry, degree theorem or independent proof gate is certified by this program.'},indent=2))


if __name__=='__main__':
    main()
