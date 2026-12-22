"""Rational Gaussian elimination for the complete prism equations.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from fractions import Fraction as F

Q=[[[1,-1],[0,1]],[[1,0],[-1,1]]]
symidx={(0,0):0,(0,1):1,(0,2):2,(1,1):3,(1,2):4,(2,2):5}

def prism_step(check):
    def mul(a,b):
        return [[sum(F(x)*F(y) for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    def inv2(a):
        d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
        check('unimodular matrix',abs(d),1)
        return [[F(a[1][1],d),F(-a[0][1],d)],[F(-a[1][0],d),F(a[0][0],d)]]
    def flat(a): return [x for row in a for x in row]
    def solve_linear(equations, rhs, count):
        """Rational row reduction, including consistency and uniqueness checks."""
        m=[[F(x) for x in row]+[F(y)] for row,y in zip(equations,rhs)]
        pivots=[];r=0
        for c in range(count):
            p=next((i for i in range(r,len(m)) if m[i][c]),None)
            if p is None:continue
            m[r],m[p]=m[p],m[r]
            z=m[r][c];m[r]=[v/z for v in m[r]]
            for i in range(len(m)):
                if i!=r and m[i][c]:
                    q=m[i][c];m[i]=[u-q*v for u,v in zip(m[i],m[r])]
            pivots.append(c);r+=1
        check('consistent prism system',all(any(row[:count]) or row[-1]==0 for row in m))
        check('unique prism solution',len(pivots),count)
        result=[F(0)]*count
        for i,c in enumerate(pivots):result[c]=m[i][-1]
        return result

    def step(state,edge):
        P=mul(state['P'],Q[edge]);R=inv2(P);w=[R[0][1],R[1][1],-R[0][1]-R[1][1]]
        check('nonzero canonical target weights',all(w))
        x,y=w[:2];d=[-x-2*y,-2*x-y,x-y]
        M=mul(mul(R,state['B0']),P);ll=[M[1][1]-M[1][0],M[0][0]-M[0][1],M[1][1]]
        tt=state['t'];I=[tt*ww+dd*(lll-tt) for ww,dd,lll in zip(w,d,ll)]
        W=[tt*ww-dd*(lll-tt) for ww,dd,lll in zip(w,d,ll)]
        aa=state['V'][edge][edge];bb=state['delta'][edge]
        eq=[];rr=[]
        for vj in [1,2]:
            vec=[F(0)]*3;vec[0]=-w[0];vec[vj]=w[vj]
            for row in range(3):
                co=[F(0)]*6
                for col in range(3):co[symidx[tuple(sorted((row,col)))]]+=vec[col]
                eq.append(co);rr.append((I[vj] if row==vj else 0)-(I[0] if row==0 else 0))
        eq.append([0,0,0,0,0,1]);rr.append(aa)
        vs=solve_linear(eq,rr,6)
        V=[[vs[symidx[tuple(sorted((r,c)))]] for c in range(3)] for r in range(3)]
        deq=[[-w[0],w[1],0],[-w[0],0,w[2]],[0,0,1]]
        delta=solve_linear(deq,[W[1]-W[0],W[2]-W[0],2*aa-bb],3)
        cc=w[2]*w[2]*aa-w[2]*I[2];ee=w[2]*(2*aa-bb)-W[2]
        formula=[[ (I[r]/w[r] if r==c else 0)+cc/(w[r]*w[c]) for c in range(3)] for r in range(3)]
        check('linear solve versus printed variation formula',V,formula)
        check('linear solve versus printed derivative formula',delta,[(u+ee)/ww for u,ww in zip(W,w)])
        increment=(bb-aa)/state['denom']
        check('integral target invariants',all(v.denominator==1 for v in flat(V)+delta+[increment]))
        record={'edge':edge,'P':P,'native_increment':increment,'V':V,'delta':delta,
                'B':M,'weights':w,'I':I,'W':W}
        return {**state,'P':P,'V':V,'delta':delta,'S':state['S']+increment,
                'word':state['word']+str(edge),'steps':state['steps']+[record]}

    return step
