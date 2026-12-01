#!/usr/bin/env python3
"""Finite original-array source maps, retained coefficients and supplied curve record.

This entrypoint contains the exact mathematical functions of the admitted
raw-parent, common-lift, curve-normal and compact-ledger source packets. It reads only the
specified supplied common fan, compact ledger, infinity endpoint and saved
independent-arithmetic metadata. It prints its mathematical
records and performs no source edits, admission, archival replay or scheduling.
The original420/149 upper inputs,136442-cone arrays and their historical output
files remain unreconstructed. These checks carry their existing bounded scope.
"""
from fractions import Fraction
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]

SOURCE_FUNCTIONS=[{'source': 'code/S6_SERIES_PUBLISH_c13_K111_original_raw_parents.py', 'function': 'lower_calculation'}, {'source': 'code/S6_SERIES_PUBLISH_c13_K111_original_common_lifts.py', 'function': 'coefficient_checks'}, {'source': 'code/S6_SERIES_PUBLISH_c13_K111_original_curve_normals.py', 'function': 'verify_record'}, {'source': 'code/S6_SERIES_PUBLISH_c13_K111_original_compact_ledger.py', 'function': 'verify_maps'}]

# Exact source: code/S6_SERIES_PUBLISH_c13_K111_original_raw_parents.py :: lower_calculation
def lower_calculation():
    from sympy import Matrix
    A=(0,0,0,1); B1=(-1,0,0,1); B2=(-2,-1,0,1); B3=(-1,-1,0,1)
    U=[(*v,1,0) for v in [(0,0),(-5,0),(-10,-3),(-13,-6),(-8,-6),(-3,-3)]]
    raw=[(A,B1,U[1],U[2])]+[(A,B1,(-10-k,-3-k,1,0),(-11-k,-4-k,1,0)) for k in range(3)]+[(A,B1,U[3],B2)]+[(A,B3,(-13+k,-6,1,0),(-12+k,-6,1,0)) for k in range(5)]+[(A,B3,U[3],B2),(A,B3,U[4],U[5])]
    matrix=lambda c:Matrix.hstack(*map(Matrix,c))
    fan=[]
    for k,c in enumerate(raw):
        if matrix(c).det()<0:c=(c[1],c[0],c[2],c[3])
        fan.append((k,c))
    assert [matrix(c).det() for _,c in fan]==[3]+[1]*10+[2]
    records=[]
    for v in [(-9,-2,1,1),(-7,-1,1,1),(-6,-5,1,1)]:
        nxt=[]
        for k,c in fan:
            M=matrix(c); a=M.inv()*Matrix(v)
            assert M*a==Matrix(v)
            if min(a)<0 or sum(1 for x in a if x>0)<2:
                nxt.append((k,c));continue
            children=[]
            for j,x in enumerate(a):
                if x<=0:continue
                cc=list(c);cc[j]=v;N=matrix(cc)
                assert 0<N.det()<M.det()
                assert M*(M.inv()*N)==N
                children.append(int(N.det()));nxt.append((k,tuple(cc)))
            records.append({'ray':v,'raw_owner':k,'parent':c,'barycentric':list(map(str,a)),'child_determinants':children})
        fan=nxt
    assert len(fan)==22 and all(matrix(c).det()==1 for _,c in fan)
    assert [r['barycentric'] for r in records]==[
        ['1/3','2/3','1/3','2/3'],['1/2','1/2','1/2','0'],
        ['1/2','0','1/2','1/2'],['1/2','1/2','1/2','1/2']]
    return records


# Exact source: code/S6_SERIES_PUBLISH_c13_K111_original_common_lifts.py :: coefficient_checks
def coefficient_checks():
    import sympy as s
    P,p,f,eta,X0,Y0,fn,fc=s.symbols('P p f eta X0 Y0 fn fc',nonzero=True)
    i,j,k=s.symbols('i j k',integer=True)
    A=23*i+11*j;B=3*i+3*j;u=2*i+j
    Xc=P**A*p**(-i-j)*f**u/(X0*Y0);Zc=P**B*p**(3*i+2*j)*Y0
    D=P**(A+B)*p**(2*i+j)*f**u;S=P**(2*(1-k))*D
    native=eta*P**(2*k)/(X0*fn);common=eta*P**2*Xc*Zc/fc
    assert s.simplify(common-S*fn/fc*native)==0
    assert s.simplify((S*fn/fc)*(S**-1*fc/fn))==1
    an,ac,cn,cc,En,Ec,xn,xc,b,EOn,EOc=s.symbols('an ac cn cc En Ec xn xc b EOn EOc',nonzero=True)
    cases=[(-(an-1)*En,-(ac-1)*Ec,1/(an-1),1/(ac-1),S*En/Ec),
           ((cn-1)*En/cn,(cc-1)*Ec/cc,1/(cn-1),1/(cc-1),S*cc*En/(cn*Ec)),
           ((xn-b)*EOn/(b*(xn-1)),(xc-b)*EOc/(b*(xc-1)),xn-1,xc-1,S*(xn-b)*EOn/((xc-b)*EOc))]
    for f_native,f_common,e_native,e_common,wanted in cases:
        coefficient=S*f_native/f_common*e_native/e_common
        assert s.cancel(coefficient-wanted)==0
        assert s.cancel(coefficient/coefficient)==1
    F=s.Matrix([[-1,-1,A,-i-j],[0,1,B,3*i+2*j],[0,0,1,0],[0,0,0,1]])
    Finv=s.Matrix([[-1,-1,A+B,2*i+j],[0,1,-B,-3*i-2*j],[0,0,1,0],[0,0,0,1]])
    assert F*Finv==Finv*F==s.eye(4)
    assert F*s.Matrix([-1,0,0,0])==s.Matrix([1,0,0,0])
    assert s.expand(A+B+2-2*k-(2*i+j)-12*(2*i+j))==j+2-2*k
    # This period word has a nonempty original-cell overlap, independently
    # of the unavailable internal triangulation.
    zero_cell=[(0,0),(-5,0),(-10,-3),(-13,-6),(-8,-6),(-3,-3)]
    common_cell=[(0,0),(-12,0),(-23,-3),(-11,-3)]
    def strict_inside(point,polygon):
        return all((q[0]-v[0])*(point[1]-v[1])-(q[1]-v[1])*(point[0]-v[0])>0 for v,q in zip(polygon,polygon[1:]+polygon[:1]))
    assert strict_inside((-2,-1),zero_cell) and strict_inside((-9,-1),common_cell)
    assert (-(-2)-(-1)+23*(-1)+11*1,-1+3*(-1+1))==(-9,-1)
    witness_map={i:-1,j:1,k:1,X0:P**-2,Y0:(P*p)**-1}
    assert s.simplify(Zc.subs(witness_map,simultaneous=True)-P**-1*p**-2)==0
    assert s.simplify(D.subs(witness_map,simultaneous=True)-P**-12*p**-1*f**-1)==0
    return {'bands':[1,2],'word_domain':'all integer (i,j)','native':'eta*P^(2k)/(X0*f_b(Q^kY0))','common':'eta*P^2*Xc*Zc/f_b(QZc)','D':'P^(26i+14j)*p^(2i+j)*f0^(2i+j)','full_coefficient':'P^(2(1-k))*D*f_b(Q^kY0)/f_b(QZc)','inverse':'P^(2(k-1))*D^-1*f_b(QZc)/f_b(Q^kY0)','Cartier_frames':['S*E_n/E_c','S*(c_c/c_n)*E_n/E_c','S*((x_n-b)/(x_c-b))*E_O,n/E_O,c'],'witness':{'word':[-1,1],'band':1,'domain':'small positive fixed p, 0<p<1 and 0<P<sqrt(p), inside the original source domain','Q':'P^3*p','b':'P^2','X0':'P^-2','Y0':'(P*p)^-1','native_ray':[-2,-1,1,0],'common_ray':[-9,-1,1],'x_n':'P^2','x_c':'P^2/p','D':'P^-12*p^-1*f0^-1','Gamma':'0','theta_arguments':'1<x_c/b=1/p<Q^-1 and Q<x_c<1; also Q<b<1','reason':'Both source points lie on the stated source domains; the native point is x_n=b, while neither target theta argument is an integer Q power. The displayed parent-word valuation points lie strictly inside both original cells.'},'boundary_scope':'Point and O theta zero/pole factors are resolved in the displayed Cartier generators. Base-divisor orders are explicit; extension on unavailable complete original arrays remains requested.'}


# Exact source: code/S6_SERIES_PUBLISH_c13_K111_original_curve_normals.py :: verify_record
def verify_record():
    import sympy as s
    replay=ROOT/'agents/continuation12_IV_K111_atlas_replay/audit_sign'
    ledger=json.loads((replay/'K111_T2_compact_ledger.json').read_text())
    common=json.loads((replay/'K111_new_regular_common_fan.json').read_text())
    records=ledger['generic_curve_clutches'];physical=[r for r in records if all(r['physical_weights'])]
    assert len(records)==1926 and len(physical)==1402
    assert all(ledger['physical_owners'][r['physical_owner']]['dimension']==1 for r in physical)
    curve=records[0];N=s.Matrix.hstack(*map(s.Matrix,common['cones'][0]['rays']))
    assert curve['physical_weights']==[-1,15,-7] and curve['degrees']==[-5,76,-36]
    for end,record in curve['clutches'].items():
        F=s.Matrix(record['character_matrix']);ray=s.Matrix(record['transverse_ray']);c=s.Matrix(record['coefficient_orders'])
        assert N*c==F*ray
    degrees=s.Matrix(curve['degrees'])
    assert degrees==-sum((s.Matrix(r['coefficient_orders']) for r in curve['clutches'].values()),s.zeros(3,1))
    heights=N[2,:];native=sum(r['native_height'] for r in curve['clutches'].values())
    assert (heights*degrees)[0]==-1-native==-9
    assert sum((2*h-1)*d for h,d in zip(heights,degrees))+2*native==-2-sum(degrees)
    w=curve['physical_weights'];d=curve['degrees'];W=w[0]*w[1]*w[2]
    S=sum(Fraction(x,y) for x,y in zip(d,w));Q=sum(x*x for x in w);T=sum(x*y for x,y in zip(w,d))
    pair=[S/W,(Q*S-2*T)/W]
    saved=ledger['physical_component_ledger'][curve['physical_owner']]
    assert list(map(str,pair))==saved['pair']==['1597/11025','29161/2205']
    assert saved['second_fixed_pieces']==1
    i,j=s.symbols('i j',integer=True)
    F=s.Matrix([[0,1,23*i+11*j,12*(2*i+j)],[-1,0,3*i+3*j,0],[0,0,1,0],[0,0,0,1]])
    inv=s.Matrix([[0,-1,3*i+3*j,0],[1,0,-23*i-11*j,-12*(2*i+j)],[0,0,1,0],[0,0,0,1]])
    assert F*inv==inv*F==s.eye(4)
    for forward,back in [(s.Matrix([-i-j,3*i+2*j,0,0]),s.Matrix([3*i+2*j,i+j,0,0])),(s.Matrix([2*i+j,0,0,0]),s.Matrix([0,-2*i-j,0,0]))]:
        assert inv*forward+back==s.zeros(4,1)
    return {'producer':'K111_T2_compact_ledger.py','saved_checks':ledger['checks'],'actual_input_common_cones':len(records),'physical_generic_curves':len(physical),'generic_surface_owners':262,'sample_common_cone':0,'sample_record':curve,'sample_normal_matrix':[[int(x) for x in row] for row in N.tolist()],'sample_height_pairing':-9,'sample_physical_pair':list(map(str,pair)),'sample_saved_physical_owner':saved,'scope':'Source/interface tracing plus one complete actual curve record and the symbolic all-word one-end inverse; no original136442-input replay and no new whole-ledger execution.'}


# Exact source: code/S6_SERIES_PUBLISH_c13_K111_original_compact_ledger.py :: verify_maps
def verify_maps():
    import sympy as s
    base=ROOT/'agents/continuation12_IV_K111_atlas_replay/audit_sign'
    ledger=json.loads((base/'K111_T2_compact_ledger.json').read_text());fan=json.loads((base/'K111_new_regular_common_fan.json').read_text())
    arithmetic=json.loads((base.parent/'code/outputs/K111_compact_owner_independent.json').read_text())
    assert ledger['compact_pair']==[895,139] and arithmetic['compact_pair']==['895','139']
    assert ledger['checks']==983447 and arithmetic['checks']==484310
    owner='generic:69';rec=ledger['physical_owners'][owner]
    assert rec['common_charts']==[69,82] and all(v['charts']==2 for v in rec['endpoint_fan_counts'].values())
    normals=list(map(s.Matrix,rec['faces'][0]));normal_keys={tuple(v) for v in normals}
    cones=[list(map(s.Matrix,fan['cones'][i]['rays'])) for i in rec['common_charts']]
    tangent=[next(v for v in c if tuple(v) not in normal_keys) for c in cones]
    C=s.Matrix.hstack(*normals,tangent[0]);wall=C.inv()*(-tangent[0]-tangent[1]);assert list(wall)==[-39,28,0]
    curves=[c for c in ledger['generic_curve_clutches'] if c['physical_owner']==owner];assert len(curves)==2
    for curve in curves:
        N=s.Matrix.hstack(*map(s.Matrix,fan['cones'][curve['common_cone']]['rays']))
        assert list(N.inv()*s.Matrix([1,0,0]))==curve['physical_weights']
        for endpoint_record in curve['clutches'].values():
            assert N*s.Matrix(endpoint_record['coefficient_orders'])==s.Matrix(endpoint_record['character_matrix'])*s.Matrix(endpoint_record['transverse_ray'])
        assert s.Matrix(curve['degrees'])==-sum((s.Matrix(r['coefficient_orders']) for r in curve['clutches'].values()),s.zeros(3,1))
    c0=next(c for c in curves if c['common_cone']==69);assert c0['degrees']==[-13,11,0] and c0['physical_weights']==[-1,1,0]
    I=s.Matrix([[0,1],[1,0]]);nminus=I.inv()*s.Matrix([-13,-39]);nplus=I.inv()*s.Matrix([11,28])
    x=(nminus.T*I*nminus)[0];y=(nminus.T*I*nplus)[0];z=(nplus.T*I*nplus)[0]
    assert [x,y,z]==[1014,-793,616]
    def surface_pair(a,b,x,y,z,p):
        B=x/a**2+y/(a*b)+z/b**2
        return [-B/(a*b),-(p-x-z-2*(a/b+b/a)*y+(a*a+b*b)*B)/(a*b)]
    pair=surface_pair(s.Integer(-1),s.Integer(1),x,y,z,s.Integer(0));assert pair==ledger['physical_component_ledger'][owner]['pair']==[2423,44]
    corner='infinity:corner:1942';crec=ledger['physical_owners'][corner];assert crec['endpoint_fan_counts']['infinity']=={'charts':4,'rays':4,'kind':'complete plane'}
    endpoint=json.loads((base/'K111_new_infinity_endpoint.json').read_text());lookup={v.get('id',i):v for i,v in enumerate(endpoint['cones'])}
    ids=[i for p in ledger['compact_corner_second_fixed_pieces'] if p['physical_owner']==corner for i in p['chart_ids']]
    assert ids==[2276,2278,2283,2285]
    charts=[s.Matrix.hstack(*map(s.Matrix,lookup[i]['rays'])) for i in ids];cnormals=list(map(s.Matrix,crec['faces'][0]));keys={tuple(v) for v in cnormals}
    for c in charts:
        w=c.inv()*s.Matrix([1,0,0,0]);assert [w[next(i for i in range(4) if c[:,i]==v)] for v in cnormals]==[-1,1]
        assert all(w[i]==0 for i in range(4) if tuple(c[:,i]) not in keys)
    tt=[charts[0][:,i] for i in range(4) if tuple(charts[0][:,i]) not in keys];B=s.Matrix.hstack(*cnormals,*tt);assert B.det()==1
    inverse=B.inv();rays={tuple((inverse*c[:,i])[2:]):tuple((inverse*c[:,i])[:2]) for c in charts for i in range(4) if tuple(c[:,i]) not in keys}
    ordered=[(1,0),(0,1),(-1,0),(0,-1)];assert rays=={(1,0):(0,0),(0,1):(0,0),(-1,0):(2,0),(0,-1):(-1,2)}
    intersection=s.zeros(4)
    for i in range(4):
        prev=s.Matrix(ordered[(i-1)%4]);r=s.Matrix(ordered[i]);nxt=s.Matrix(ordered[(i+1)%4]);assert prev+nxt==s.zeros(2,1)
        assert s.det(s.Matrix.hstack(r,nxt))==1
        intersection[i,(i-1)%4]=intersection[i,(i+1)%4]=1
    divisor=[s.Matrix([-rays[r][j] for r in ordered]) for j in range(2)]
    corners=[(divisor[0].T*intersection*divisor[0])[0],(divisor[0].T*intersection*divisor[1])[0],(divisor[1].T*intersection*divisor[1])[0],s.Integer(0)]
    assert corners==[-4,4,0,0]
    auxiliary=[]
    for a in [(1,11,103,1009),(2,17,89,701)]:
        sums=[s.Integer(0)]*4;weights=[]
        for c in charts:
            w=c.inv()*s.Matrix(a);normal=[w[next(i for i in range(4) if c[:,i]==v)] for v in cnormals];tangent=[w[i] for i in range(4) if tuple(c[:,i]) not in keys]
            den=tangent[0]*tangent[1];assert den
            values=[normal[0]**2/den,normal[0]*normal[1]/den,normal[1]**2/den,(tangent[0]**2+tangent[1]**2)/den]
            sums=[x+y for x,y in zip(sums,values)];weights.append({'normal':list(map(int,normal)),'tangent':list(map(int,tangent))})
        assert sums==corners;auxiliary.append({'cocharacter':a,'weights':weights,'intersections':list(map(int,sums))})
    cpair=surface_pair(s.Integer(-1),s.Integer(1),*corners);assert cpair==ledger['physical_component_ledger'][corner]['pair']==[-8,4]
    curvevalues=[Fraction(-5884517677661433720832516179200147039685023720717,692517323612787928519526807587126340256000000),Fraction(-83730187907160166050180995681772221650262376569,53270563354829840655348215968240487712000000)]
    surfacevalues=[Fraction(5943727908830327088720935721248846341776911720717,692517323612787928519526807587126340256000000),Fraction(551192698986630725261025427857074561444990376569,53270563354829840655348215968240487712000000)]
    generic=[x+y for x,y in zip(curvevalues,surfacevalues)];assert generic==[Fraction(171,2),Fraction(35101,4)]
    corner_values=[[Fraction(889,18),Fraction(-212705,36)],[Fraction(2736),Fraction(17092)],[Fraction(-1331,9),Fraction(-7513,9)]]
    corner_total=[sum(v[i] for v in corner_values) for i in range(2)];assert corner_total==[Fraction(5275,2),Fraction(41395,4)]
    total=[x+y for x,y in zip(generic,corner_total)];assert total==[2723,19124] and (4*total[0]-total[1])/24==-343
    a,b,x,y,z,p=s.symbols('a b x y z p',nonzero=True);u,X,Y=s.symbols('u X Y');B2=x/a**2+y/(a*b)+z/b**2
    expression=p+x+z+(a*a+b*b)*B2-2*(x+y*a/b+y*b/a+z)
    assert s.expand(expression-(p-x-z-2*(a/b+b/a)*y+(a*a+b*b)*B2))==0
    return {'scope':'Two complete actual supplied surface records and exact printed rational sums; no original136442-input ledger execution and no whole-current-ledger rerun.', 'current_ledger_saved_checks':ledger['checks'],'current_arithmetic_saved_checks':arithmetic['checks'],'current_compact_pair':ledger['compact_pair'],'generic_surface':{'owner':owner,'common_charts':rec['common_charts'],'normal_rays':[list(map(int,v)) for v in normals],'tangent_rays':[[int(v) for v in next(r for r in c if tuple(r) not in normal_keys)] for c in cones],'full_wall_coefficients':[-39,28,0],'section_degrees':[-13,11,0],'intersection_matrix':[[0,1],[1,0]],'normal_Chern_vectors':[list(map(int,nminus)),list(map(int,nplus))],'normal_products':[1014,-793,616],'tangent_p1':0,'pair':[2423,44]},'corner_surface':{'owner':corner,'chart_ids':ids,'full_basis':B.tolist(),'full_inverse':inverse.tolist(),'quotient_rays':ordered,'normal_coordinate_columns':[rays[r] for r in ordered],'divisor_matrix':intersection.tolist(),'normal_divisors':[list(v) for v in divisor],'auxiliary_evaluations':auxiliary,'normal_products_and_p1':list(map(int,corners)),'pair':[-8,4]},'prescribed_original_arithmetic':{'generic':list(map(str,generic)),'corner':list(map(str,corner_total)),'compact':list(map(str,total)),'A':'-343'}}


def main():
    result={
        'status':'PASS',
        'scope':'Exact existing finite mathematical kernels; original420/149 inputs and136442-input historical arrays remain unreconstructed; no independent-proof or whole-ledger execution claim.',
        'source_functions':SOURCE_FUNCTIONS,
        'zero_lower_stellar_maps':lower_calculation(),
        'full_point_and_Cartier_coefficient':coefficient_checks(),
        'supplied_curve_and_one_end_inverse':verify_record(),
        'supplied_compact_surface_maps':verify_maps(),
    }
    print(json.dumps(result,indent=2,ensure_ascii=False,default=int))


if __name__=='__main__':main()
