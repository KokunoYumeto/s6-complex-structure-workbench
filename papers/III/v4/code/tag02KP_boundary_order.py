#!/usr/bin/env python3
r"""The normal discs in Theorem 15.7.

Compare the two base orders. The last two coefficients of the primitive
kernel vector are \((-1,1)\). Including the fibre class of order two doubles
this generator as in (15.13).
"""
from datetime import datetime,timezone
import sympy as s
P=s.Matrix([[0,1,0],[0,0,1],[1,0,0]])
Pinv=P.T
D_natural=s.Matrix([[0,0,-1,-1],[1,0,-1,-1],[0,1,-1,-1]])
D_reordered=s.Matrix([[1,0,-1,-1],[0,1,-1,-1],[0,0,-1,-1]])
assert P*Pinv==Pinv*P==s.eye(3)
assert P*D_natural==D_reordered and Pinv*D_reordered==D_natural
u=s.Matrix([0,0,-1,1])
assert D_natural.rank()==3 and D_natural*u==s.zeros(3,1)
assert D_natural[:,:3].det()==-1
assert D_natural.nullspace()==[u]
print('Base coordinate map (x0,x1,x2)->(x1,x2,x0):',P.tolist(),'inverse:',Pinv.tolist())
print('Both normal-disc boundary matrices and their exact coordinate transport agree.')
# In the full map the remaining fibre coordinate is b mod 2.
# The primitive base-kernel generator has b=1.
assert int(u[3])%2==1 and D_natural*(2*u)==s.zeros(3,1)
print('Primitive base kernel',list(u),'full kernel generator',list(2*u))
print('Completed:',datetime.now(timezone.utc).isoformat())
