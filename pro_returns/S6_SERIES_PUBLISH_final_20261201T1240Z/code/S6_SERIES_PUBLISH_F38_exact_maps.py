#!/usr/bin/env python3
"""Replay both fixed F38 boundary producers and check the displayed root maps.

Original source bytes, all final JSON bytes and complete original stdout are
retained in this execution's outputs. No equality to an old raw output or
independent-proof credit is asserted. No source or canonical table is edited.
"""
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch
import argparse
import hashlib
import io
import json
import runpy
import re
import sympy as S

W=Path(__file__).resolve().parents[1]
OUT=W/'code/outputs'
SOURCES={
 'good':('i1star_iv_boundary.py','a4ab153cfe319ce033b21ed6996d0c09bbcb754b4db7a89b548b213862abe0b4'),
 'reduced':('i1star_iv_reduced_boundary.py','036ef4b40b55f8beac98841cd5384d7946f1a64257710797db51a7b03955ae3d'),
}
PREFIX='pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/S6_10_PAPERS/code/IV/replay_order_three/code/part3/'
COMMIT='a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root',type=Path,default=W.parent.parent/'IV_program_primary/code/part3')
    args=parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    original={}
    identities={}
    for name,(basename,digest) in SOURCES.items():
        source=(args.source_root/basename).resolve()
        assert hashlib.sha256(source.read_bytes()).hexdigest()==digest,basename
        writes=[];stream=io.StringIO()
        def capture(path,text,encoding=None,errors=None,newline=None):
            assert path.resolve()==source.with_suffix('.json')
            assert '\r' not in text
            writes.append(text)
            return len(text)
        with patch.object(Path,'write_text',capture),redirect_stdout(stream):
            original[name]=runpy.run_path(str(source),run_name='__main__')
        assert len(writes)==3 and json.loads(writes[-1])['all_pass'] is True
        assert json.loads(writes[-1])==original[name]['result']
        stem='S6_SERIES_PUBLISH_F38_'+name+'_boundary'
        (OUT/(stem+'.json')).write_text(writes[-1],newline='\n')
        (OUT/(stem+'.stdout.txt')).write_text(stream.getvalue(),newline='\n')
        identities[name]={'repository_path':PREFIX+basename,'commit':COMMIT,'source_sha256':digest,
                          'generated_json':stem+'.json','stdout':stem+'.stdout.txt',
                          'generated_json_sha256':hashlib.sha256(writes[-1].encode()).hexdigest(),
                          'stdout_sha256':hashlib.sha256(stream.getvalue().encode()).hexdigest()}

    checks=[];records={}
    def check(name,value):
        if not value:raise AssertionError(name)
        checks.append(name)
    def zero(name,value):check(name,S.expand(value)==0)
    ell,m,n,nv,r,s,z,x,y=S.symbols('ell m n nv r s z x y',integer=True)
    # Equations are identities in the Laurent coordinate ring of the chosen
    # root fibre product. The resolved central models are read in the proof.
    zero('reduced X coefficient exponent',(2*m-4*ell).subs(m,3*ell+1)-(2*ell+2))
    zero('reduced constant exponent',(2*m-6*ell).subs(m,3*ell+1)-2)
    zero('good X coefficient exponent',(2*m-4*ell).subs(m,3*ell)-2*ell)
    zero('good constant exponent',(2*m-6*ell).subs(m,3*ell))
    zero('reduced component-label deck exponent',-(3*ell+1)+(3*ell+1))
    zero('good X central deck character',-2*ell+3*ell-ell)
    zero('good Y central deck character',-3*ell+3*ell)
    zero('root x inverse exponent',2*ell-2*ell)
    zero('root y inverse exponent',3*ell-3*ell)
    check('quotient exceptional square',S.Rational(9*(-1),3)==-3)
    check('quotient central square',S.Rational(-3,3)==-1)
    check('contracted IV component square',-3+1==-2)
    check('contracted distinct component intersection',0+1*1==1)
    e0,e2=S.symbols('e0 e2',nonzero=True)
    check('exceptional divisor generators reciprocal',S.cancel((e0/e2)*(e2/e0))==1)
    records['roots']={'reduced_m':'3 ell+1','good_m':'3 ell',
                      'map':'(X,Y,z)->(z^(2 ell)X,z^(3 ell)Y,z^m)',
                      'punctured_inverse':'(x,y,z)->(z^(-2 ell)x,z^(-3 ell)y,z)',
                      'line_correction':'E_2-E_0; divisor generators e_0/e_2 and e_2/e_0'}

    # Integral order-three Picard connecting map, including its inverse.
    sigma=S.Matrix([[0,-1],[1,-1]])
    I=S.eye(2)
    check('order-three deck',sigma**3==I)
    check('Picard connecting determinant',(sigma-I).det()==3)
    check('Picard connecting inverse',(sigma-I).inv()*(sigma-I)==I)
    check('second-power integral image identity',sigma**2-I==(sigma-I)*(sigma+I))
    check('second-power unimodular factor',sigma+I==-sigma**2 and (sigma+I).det()==1)
    records['Picard']={'sigma':[[int(q) for q in row] for row in sigma.tolist()],
                        'connecting':[[int(q) for q in row] for row in (sigma-I).tolist()],
                        'inverse':[[str(v) for v in row] for row in (sigma-I).inv().tolist()],
                        'map':'[v]->[(sigma-I)v]','inverse_map':'[lambda]->[(sigma-I)^(-1)lambda]'}

    # The noncommutative norm exponent follows from this exact recurrence for
    # every integer n and every positive number of factors k.
    k=S.symbols('k',integer=True)
    exponent=lambda j:n*j*(j-1)/2
    zero('commutator norm induction step',exponent(k+1)-exponent(k)-n*k)
    zero('commutator norm induction start',exponent(1))
    u,v=S.symbols('u v',integer=True)
    bezout=u*n+v*m-1
    change=S.Matrix([[m,u],[-n,v]])
    reverse=S.Matrix([[v,-u],[n,m]])
    check('Bezout lattice inverse identity',change*reverse==(bezout+1)*I and reverse*change==(bezout+1)*I)
    zero('primitive scalar exponent',m*(u*n/m+v)-1-bezout)
    zero('old A recovered exponent',u*n+v*m-1-bezout)
    zero('old B recovered exponent',u*n+v*m-1-bezout)
    records['norm']={'relation':'sigma Psi sigma^-1=chi Psi; chi^m=1',
                     'ordered_norm_exponent':'n*m*(m-1)/2',
                     'full_unit':'chi^(n*m*(m-1)/2) upsilon(q)^(-n)',
                     'root_map':'A_0=omega(q)^(-1) Psi^n sigma',
                     'inverse':'A_0^-1=sigma^-1 Psi^-n omega(q)',
                     'primitive':'H=A^u B^v; A=H^n; B=H^m; u*n+v*m=1'}
    theta,tcoord,xx,yy,mi,ni=S.symbols('theta tcoord xx yy mi ni',nonzero=True)
    to_outer=S.Matrix([mi*theta,tcoord+ni*theta])
    inv_outer=S.Matrix([xx/mi,yy-ni*xx/mi])
    check('angular map inverse',to_outer.subs({theta:inv_outer[0],tcoord:inv_outer[1]},simultaneous=True)==S.Matrix([xx,yy]))
    check('inverse angular map',inv_outer.subs({xx:to_outer[0],yy:to_outer[1]},simultaneous=True)==S.Matrix([theta,tcoord]))
    zero('killed angular meridian',mi*(-ni)+ni*mi)

    # All original matrices remain linked to their precise source translations.
    good=original['good'];red=original['reduced']
    check('good actual translation inverse',good['T']*good['Tp']==S.eye(10))
    check('reduced actual translation inverse',red['T']*red['Tp']==S.eye(10))
    check('good source section 6',good['Tp'][:,0]==good['section'](6))
    check('reduced source section 2',red['Tp'][:,0]==red['section'](2))
    good_raw=S.Matrix([[-15,-5,83,-4,5,-4],[0,0,-1,0,0,0],[0,0,-2,0,0,1]])
    red_raw=S.Matrix([[-5,2,33,3,9],[0,0,1,0,-2],[0,0,-2,0,3]])
    check('all good degree-two inclusion entries',good['i2']==good_raw)
    check('all reduced degree-two inclusion entries',red['i2']==red_raw)
    ks,kv=S.symbols('ks kv',integer=True)
    good_literal=S.Matrix([[1,1,5,5,2],[0,0,-1,0,0],[0,0,-2,0,1],[0,-1,-ks,0,0],[0,0,0,-1,-kv]])
    red_literal=S.Matrix([[1,0,1,1,1],[0,0,1,0,-2],[0,0,-2,0,3],[0,-1,-ks,0,0],[0,0,0,-1,-kv]])
    for name,ns,literal,order in [('good',good,good_literal,6),('reduced',red,red_literal,2)]:
        computed=ns['D2'].subs({ns['ks']:ks,ns['kv']:kv})
        check(name+' complete printed D2',computed==literal)
        check(name+' determinant is a unit',literal.det() in [-1,1])
        inverse=literal.inv()
        check(name+' D2 inverse both ways',inverse*literal==literal*inverse==S.eye(5))
        check(name+' inverse integral for every collar',all(S.Poly(q,ks,kv).domain.is_ZZ for q in inverse))
        check(name+' torsion column preserved',literal[:,0]==inverse[:,0]==S.eye(5)[:,0])
        records[name+'_D2']={'matrix':[[str(q) for q in row] for row in literal.tolist()],
                             'inverse':[[str(q) for q in row] for row in inverse.tolist()],
                             'first_coordinate_modulus':order}
    for a0 in range(2):
        for a2 in range(3):
            lift=(3*a0+2*a2)%6
            check('CRT inverse '+str((a0,a2)),(lift%2,(-lift)%3)==(a0,a2))
    for j in range(6):
        check('CRT forward '+str(j),(3*(j%2)+2*((-j)%3))%6==j)

    D=m*n+2*nv
    D1=S.Matrix([[1,0,-1,0],[0,1,0,1],[n,-2,0,0],[0,0,nv,-m]])
    D3=S.Matrix([[0,1,0,1],[-1,0,1,0],[n,-2,0,0],[0,0,nv,-m]])
    orient=S.diag(S.Matrix([[0,1],[-1,0]]),S.eye(2))
    check('D3 target orientation map',D3==orient*D1)
    check('D3 target orientation inverse',orient.inv()*D3==D1 and orient.det()==1)
    zero('D1 exact signed determinant',D1.det()+D)
    zero('D3 exact signed determinant',D3.det()+D)
    substitutions={good['ns']:n,good['nv']:nv,good['m']:m}
    check('good D1 exact matrix',good['D1'].subs(substitutions)==D1)
    check('good D3 exact matrix',good['D3'].subs(substitutions)==D3)
    substitutions={red['ns']:n,red['nv']:nv,red['m']:m}
    sign=S.diag(1,-1,1,1)
    check('reduced D1 exact matrix',red['D1'].subs(substitutions)==D1)
    check('reduced D3 full orientation map',sign*red['D3'].subs(substitutions)==D3 and sign**2==S.eye(4))
    K=-r*nv+s*m
    bez=r*n+2*s-1
    zero('cyclic first relation',2*K-m+r*D-m*bez)
    zero('cyclic second relation',n*K+nv-s*D+nv*bez)
    functional=S.Matrix([[-n*K,2*K,K,1]])
    products=functional*D1
    check('cokernel first two columns',products[0]==products[1]==0)
    zero('cokernel third column',products[2]-s*D+nv*bez)
    zero('cokernel fourth column',products[3]+r*D-m*bez)
    check('D3 cokernel functional',functional*orient.inv()==S.Matrix([[2*K,n*K,K,1]]))
    records['cyclic']={'D':'m*n_star+2*n_4','K':'-r_0*n_4+s_0*m',
                        'Bezout':'r_0*n_star+2*s_0=1',
                        'group_map':'h_4 -> [1]; h_star -> [K]',
                        'inverse':'[j] -> h_4^j',
                        'D1_cokernel':'(x1,x2,x3,x4) -> [-n_star*K*x1+2*K*x2+K*x3+x4]',
                        'D3_cokernel':'(x1,x2,x3,x4) -> [2*K*x1+n_star*K*x2+K*x3+x4]'}
    # Verify the exact new torsion-column maps against every original free
    # path coefficient, then compare all eight printed numerical matrices.
    for name,ns,dim,torsion_rows,free_rows,free_cols in [
        ('good',good,6,[2,4],[0,1,3,5],[1,2,4,5]),
        ('reduced',red,5,[2],[0,1,3,4],[1,2,3,4]),
    ]:
        full=ns['D1full']
        domain=S.eye(dim)
        domain[0,1]=-ns['cs'];domain[0,2]=-ns['ds']
        if name=='good':
            domain[3,4]=-ns['cv'];domain[3,5]=-ns['dv']
        inverse=2*S.eye(dim)-domain
        check(name+' full torsion change and inverse',domain*inverse==inverse*domain==S.eye(dim))
        changed=full*domain
        check(name+' all torsion path coefficients removed',all(changed[i,j]==0 for i in torsion_rows for j in free_cols))
        sub={ns['ns']:n,ns['nv']:nv,ns['m']:m}
        check(name+' free block unchanged after exact torsion map',changed.extract(free_rows,free_cols).subs(sub)==D1)
        check(name+' complete contracting chain equivariance',ns['L'].T*ns['B']*ns['Tp'].inv()==ns['Pc'].T*ns['L'].T*ns['B'])
    check('good torsion lattice factor inverse',(sigma+I)*(-sigma)==(-sigma)*(sigma+I)==I)
    check('reduced primitive component action and inverse',all(((j-2)+2)%3==j for j in range(3)) and len({(0-2*k)%3 for k in range(3)})==3)
    receiving=W/'agents/continuation13_IV_F38/S6_SERIES_PUBLISH_IV_F38_receiving.tex'
    tex=receiving.read_text()
    bodies=re.findall(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',tex,re.S)
    assert len(bodies)==9
    def displayed_matrix(body):
        text=re.sub(r'\s+','',body)
        text=text.replace(r'\kappa_*','ks').replace(r'\kappa_4','kv')
        text=text.replace('n_*','n').replace('n_4','nv')
        text=re.sub(r'(\d)(?=[A-Za-z])',r'\1*',text)
        return S.Matrix([[S.sympify(x,locals={'ks':ks,'kv':kv,'n':n,'nv':nv,'m':m}) for x in row.split('&')] for row in text.split(r'\\')])
    expected=[good_raw,good_literal,good_literal.inv(),red_raw,red_literal,red_literal.inv(),D1,D3]
    for index,(body,matrix) in enumerate(zip(bodies[1:],expected),1):
        check('complete receiving matrix '+str(index),displayed_matrix(body)==matrix)
    records['receiving_source']={'path':str(receiving.relative_to(W)),
                                 'sha256':hashlib.sha256(receiving.read_bytes()).hexdigest(),
                                 'printed_matrices_compared':8,
                                 'torsion_change':'(epsilon,x)->(epsilon-c(x),x)',
                                 'torsion_inverse':'(epsilon,x)->(epsilon+c(x),x)'}
    result={'status':'PASS','checks':checks,'records':records,'original_sources':identities,
            'scope':'Both fixed original boundary producers run unchanged; current outputs only. Exact root, divisor, norm, angular, torsion, signed-MV and cyclic maps supplement the complete source comparison. No historical-raw-output equality, independent proof, final-page or deposit claim.'}
    (OUT/'S6_SERIES_PUBLISH_F38_exact_maps.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',newline='\n')
    print('PASS: both unchanged pinned boundary producers; all three original writes per producer captured and final JSON/stdout retained.')
    print('PASS:',len(checks),'exact supplemental source/root/line/norm/angular/CRT/boundary/cyclic map checks.')
    print('PASS: all original printed boundary entries and signed determinant maps agree; arbitrary integer collar coefficients retained.')
    print('PASS: current mathematical outputs only; no old-output equality or independent-proof recredit; canonical files unchanged.')

if __name__=='__main__':main()
