"""Determinants and dual coordinates for cones with four lattice rays.

Lattice implementation: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from fractions import Fraction as F
from functools import reduce, lru_cache
from itertools import combinations
from math import gcd

def det3(a,b,c):
 return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])

def matrix(c): return tuple(tuple(v[i] for v in c) for i in range(len(c[0])))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mv(a,v): return tuple(dot(row,v) for row in a)
def mm(a,b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))

@lru_cache(maxsize=131072)
def _det(c):
 if len(c)==3:return det3(*c)
 a,b,d,e=c
 return a[0]*det3(b[1:],d[1:],e[1:])-a[1]*det3((b[0],b[2],b[3]),(d[0],d[2],d[3]),(e[0],e[2],e[3]))+a[2]*det3((b[0],b[1],b[3]),(d[0],d[1],d[3]),(e[0],e[1],e[3]))-a[3]*det3(b[:3],d[:3],e[:3])
def det(c):return _det(tuple(tuple(v) for v in c))

@lru_cache(maxsize=131072)
def _adj(c):
 n=len(c);out=[]
 for i in range(n):
  row=[]
  for j in range(n):
   minor=tuple(tuple(c[k][l] for l in range(n) if l!=j) for k in range(n) if k!=i)
   d=det3(*minor) if n==4 else minor[0][0]*minor[1][1]-minor[0][1]*minor[1][0]
   row.append((-1)**(i+j)*d)
  out.append(tuple(row))
 return tuple(out)
def adj(c):return _adj(tuple(tuple(v) for v in c))
def bary(c,v):return tuple(F(x,det(c)) for x in mv(adj(c),v))
def prim(v):
 g=reduce(gcd,(abs(x) for x in v));return tuple(x//g for x in v)
def orient(c):
 c=tuple(tuple(v) for v in c)
 d=det(c)
 if d==0:raise ValueError('zero-volume cone')
 return c if d>0 else (c[1],c[0],*c[2:])
def facets(c):return [tuple(sorted(f)) for f in combinations(c,len(c)-1)]
def volume(c):return F(abs(det(c)),6*reduce(lambda a,b:a*b,(v[2]+v[3] for v in c),1))
def serial(x):
 if isinstance(x,F):return x.numerator if x.denominator==1 else str(x)
 if isinstance(x,dict):return {k:serial(v) for k,v in x.items()}
 if isinstance(x,(tuple,list)):return [serial(v) for v in x]
 if isinstance(x,set):return [serial(v) for v in sorted(x)]
 return x

if __name__=='__main__':
 import sympy as sp
 from itertools import product
 count=0
 # Independent library comparison includes singular, nonunit and mixed-sign matrices.
 for a,b,c,d in product(range(-2,3),repeat=4):
  C=((a,b,1,0),(c,d,0,1),(1,0,1,1),(0,1,1,-1))
  M=sp.Matrix(matrix(C));J=sp.Matrix(adj(C))
  assert det(C)==M.det()
  assert J==M.adjugate()
  assert J*M==M*J==det(C)*sp.eye(4)
  count+=1
 print('helper checks:',count,'exact determinants and adjugates')
