"""Joint type-IV-star and type-III caps. Integral inclusions and inverse maps.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
from hashlib import sha256
import sympy as s
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

ROOT=Path(__file__).resolve().parents[1]


def complete_inverse_maps(result):
    k6,k2=s.symbols('kappa_IVstar kappa_III',integer=True)
    tau,g1,g2,c6,c2=s.symbols('tau g1 g2 C6 C2',integer=True)
    inverse_records=[]
    for case in result['cases']:
        b=case['b']
        if b==6:
            s6,s2=-g1,g2-g1
        elif b==3:
            s6,s2=-g2-2*g1,-g1
        elif b==2:
            s6,s2=g1,g2-3*g1
        else:
            s6,s2=g2+2*g1,-g2-3*g1
        r6,r2=-c6-k6*s6,-c2-k2*s2
        if b==6: eta=tau-r6-r2-3*s2
        elif b==3: eta=tau-2*r6-s6-r2
        elif b==2: eta=tau-r6-r2-s2
        outputs=s.Matrix([tau,g1,g2,c6,c2] if b>1 else [g1,g2,c6,c2])
        inputs=s.Matrix([eta,r6,s6,r2,s2] if b>1 else [r6,s6,r2,s2])
        Ai=inputs.jacobian(outputs)
        A=s.Matrix([[s.sympify(x,locals={str(k6):k6,str(k2):k2}) for x in row]
                    for row in case['H2_MV']])
        assert (A*Ai-s.eye(A.rows)).applyfunc(s.expand)==s.zeros(A.rows)
        assert (Ai*A-s.eye(A.rows)).applyfunc(s.expand)==s.zeros(A.rows)
        inverse_records.append({'b':b,'inverse':[[str(x) for x in row] for row in Ai.tolist()],
                                'recovered_coordinates':[str(s.expand(x)) for x in inputs],
                                'finite_coordinate_modulus':b if b>1 else None})
    m6,m2,n6,n2,u,v=s.symbols('m6 m2 n6 n2 u v',integer=True)
    D=m2*n6+m6*n2
    e=n6*u+m6*v-1
    a=n2*u-m2*v
    A=s.Matrix([[1,0,-1,0],[0,1,0,1],[n6,-m6,0,0],[0,0,n2,-m2]])
    V1=s.Matrix([[1,0,1,0],[0,1,0,-1],[0,0,1,0],[0,0,0,1]])
    Vi1=s.Matrix([[1,0,-1,0],[0,1,0,1],[0,0,1,0],[0,0,0,1]])
    U1=s.Matrix([[1,0,0,0],[0,1,0,0],[-n6,m6,1,0],[0,0,0,1]])
    Ui1=s.Matrix([[1,0,0,0],[0,1,0,0],[n6,-m6,1,0],[0,0,0,1]])
    C=s.Matrix([[n6,m6],[n2,-m2]])
    assert U1*A*V1==s.diag(s.eye(2),C)
    assert U1*Ui1==Ui1*U1==V1*Vi1==Vi1*V1==s.eye(4)
    V2=s.Matrix([[u,-m6],[v,n6]])
    Vi2=s.Matrix([[n6,m6],[-v,u]])
    U2=s.Matrix([[1,0],[-a,1]])
    Ui2=s.Matrix([[1,0],[a,1]])
    assert (V2*Vi2-(e+1)*s.eye(2)).applyfunc(s.expand)==s.zeros(2)
    assert (Vi2*V2-(e+1)*s.eye(2)).applyfunc(s.expand)==s.zeros(2)
    assert U2*Ui2==Ui2*U2==s.eye(2)
    error=s.Matrix([[e,0],[-a*e,0]])
    assert (U2*C*V2-s.diag(1,-D)-error).applyfunc(s.expand)==s.zeros(2)
    U=s.diag(s.eye(2),U2)*U1
    V=V1*s.diag(s.eye(2),V2)
    assert (U*A*V-s.diag(1,1,1,-D)-s.diag(s.zeros(2),error)).applyfunc(s.expand)==s.zeros(4)
    # These are polynomial identities. Setting the retained Bezout relation
    # e=0 gives integral inverse maps at every signed primitive local pair.
    c=m2*v-n2*u
    assert s.expand(m6*c-m2+u*D-m2*e)==0
    assert s.expand(n6*c+n2-v*D+n2*e)==0
    assert s.expand(-n6*(-u*D)+m6*(v*D)-D*(1+e))==0
    finite=[]
    for j in range(6):
        x,y=j%3,j%2
        assert (4*x+3*y)%6==j
        finite.append({'eta6':j,'eta3':x,'eta2':y,'inverse_mod6':(4*x+3*y)%6})
    cc,dd=s.symbols('c d',integer=True)
    path=s.Matrix([[1,cc,dd],[0,1,0],[0,0,1]])
    path_inverse=s.Matrix([[1,-cc,-dd],[0,1,0],[0,0,1]])
    assert path*path_inverse==path_inverse*path==s.eye(3)
    assert s.Matrix([[-1,-cc,-dd]])*path_inverse==s.Matrix([[-1,0,0]])
    uu,vv=s.symbols('u_source v_source')
    xx=uu*vv-(vv-uu)/2
    tt=xx*(vv-uu)/2
    yy=xx*(uu+vv)/2
    assert s.expand(yy**2-xx**3-tt*xx-tt**2)==0
    assert s.cancel((yy-tt)/xx)==uu and s.cancel((yy+tt)/xx)==vv
    serial=lambda M:[[str(x) for x in row] for row in M.tolist()]
    out={'middle_inverses':inverse_records,'outer_map':serial(A),
         'domain_V1':serial(V1),'domain_V1_inverse':serial(Vi1),
         'target_U1':serial(U1),'target_U1_inverse':serial(Ui1),
         'domain_V2':serial(V2),'domain_V2_inverse':serial(Vi2),
         'target_U2':serial(U2),'target_U2_inverse':serial(Ui2),
         'bezout_relation':str(e)+' = 0','unrestricted_diagonal':['1','1','1',str(-D)],
         'polynomial_error_before_imposing_bezout':serial(s.diag(s.zeros(2),error)),
         'cyclic_generator_map':{'h2':'1','h6':str(c),'inverse':'j -> h2^j',
                                 'relation_exponents':[str(-u*D),str(v*D)]},
         'CRT_mod6':finite,'finite_path_change':serial(path),
         'finite_path_inverse':serial(path_inverse),
         'rational_chart':{'x':str(xx),'t':str(tt),'y':str(yy),'domain':'x != 0'},
         'scope':'Symbolic maps for all integer collar and path coefficients with signed primitive norms.'}
    for record in inverse_records:print('FULL MIDDLE INVERSE b=',record['b'],record['recovered_coordinates'])
    print('FULL OUTER REDUCTION: U D1 V = diag(1,1,1,-D), with all U/V inverses and the exact Bezout polynomial error retained.')
    print('FULL GROUP MAP: h2 -> 1, h6 -> m2*v-n2*u; inverse j -> h2^j. Both relations and their converse verified.')
    print('PASS: four symbolic middle inverses; exact CRT/path inverses; unrestricted integral outer reduction; complete cyclic-presentation and rational-source maps.')
    return out


def main():
    path=ROOT/'results'/'caps'/'iv_star_iii_joint.json'
    result=json.loads(path.read_text(encoding='utf-8'))
    data=json.dumps(result,sort_keys=True,separators=(',',':'),ensure_ascii=False)
    assert sha256(data.encode('utf-8')).hexdigest()=='c79bd4eec778c2d0cac6558f081327613202b4a6ea8d75dd114ebbb58d33babb'
    result['complete_inverse_maps']=complete_inverse_maps(result)
    target=ROOT/'results'/'caps'/'02SO_maps.json'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
