#!/usr/bin/env python3
"""Check supplied minimal lower maps and the printed original blowup variation.

The actual input is the supplied2022-cone one-end array. All twelve minimal
three-chart lower stars and full L coefficient inverses are checked. The old
321 exceptional degrees are supplied only as their four printed frequencies;
their exact arithmetic is checked without reconstructing the missing ordered
325-ray arrays,3888 original chart matrices or3852 blowdown records.
"""
from pathlib import Path
import argparse
import json
from sympy import Matrix,Rational,zeros

ROOT=Path(__file__).resolve().parents[1]


def calculate():
    path=ROOT/'agents/continuation12_IV_K111_atlas_replay/audit_sign/K111_new_one_endpoint.json';data=json.loads(path.read_text())
    assert len(data['cones'])==2022 and data['checks']==15217 and data['lower_labels']==12
    H=Matrix([[1,0,3,0],[0,1,1,0],[0,0,1,0],[0,0,0,1]]);Hi=H.inv();delta=Matrix([0,1,0,0]);up=Matrix([1,1,0,0]);uc=zeros(4,1);records=[]
    for l in range(12):
        normal=[(0,l,0,1),(0,l+1,0,1)];ids=[i for i,c in enumerate(data['cones']) if set(normal)<=set(map(tuple,c['rays']))];assert len(ids)==3
        rays=sorted({tuple(r) for i in ids for r in data['cones'][i]['rays'] if tuple(r) not in normal},key=lambda v:v[0])
        assert rays==[(0,12,1,0),(1,l+13,1,1),(2,l+13,1,1),(3,13,1,0)]
        assert tuple(H*Matrix(rays[0]))==rays[-1]
        for i in ids:
            rec=data['cones'][i];B=Matrix.hstack(*map(Matrix,rec['rays']));assert abs(B.det())==1 and B.inv()==Matrix(rec['inverse'])
            assert list(B.inv()*delta)==rec['physical_weights']
            assert [2*v[2]+v[3]-1 for v in rec['rays']]==rec['canonical_orders']
        walls=[]
        for i,r in enumerate(rays[:-1]):
            left=tuple(Hi*Matrix(rays[-2])) if i==0 else rays[i-1];right=rays[i+1]
            B=Matrix.hstack(*map(Matrix,normal+[r,left]));assert abs(B.det())==1
            column=B.inv()*(-Matrix(left)-Matrix(right));assert column[3]==0
            walls.append({'ray':r,'left':left,'right':right,'full_matrix':B.tolist(),'full_inverse':B.inv().tolist(),'normal_and_self_intersection':list(column[:3])})
        assert [w['normal_and_self_intersection'] for w in walls]==[[-1,-1,-2],[0,1,-2],[1,0,-2]]
        matches=[m for m in data['period_maps'] if set(normal)<=set(map(tuple,m['source_face']))];assert len(matches)==1
        period=matches[0];Bs=Matrix.hstack(*map(Matrix,data['cones'][period['source_chart']]['rays']));Bt=Matrix.hstack(*map(Matrix,data['cones'][period['target_chart']]['rays']))
        E=Bt.inv()*H*Bs;Ei=Bs.inv()*Hi*Bt
        assert E==Matrix(period['matrix']) and Ei==Matrix(period['inverse']) and E*Ei==Matrix.eye(4)
        for unit,saved in zip([up,uc],period['units']):
            forward=Bt.inv()*unit;back=-Bs.inv()*Hi*unit
            assert list(forward)==saved['forward'] and list(back)==saved['inverse'] and Ei*forward+back==zeros(4,1)
        records.append({'label':l,'chart_indices':ids,'normal_rays':normal,'source_lifts':rays,'walls':walls,'full_period':period,'normal_degrees':[[-1,0,1],[-1,1,0]]})
    I=Matrix([[-2,1],[1,-2]]);minus=I.inv()*Matrix([0,1]);plus=I.inv()*Matrix([1,0]);refminus=-plus;refplus=plus
    products=lambda a,b:[(a.T*I*a)[0],(a.T*I*b)[0],(b.T*I*b)[0]]
    minimal=products(minus,plus);reference=products(refminus,refplus);assert minimal==[Rational(-2,3),Rational(-1,3),Rational(-2,3)] and reference==[Rational(-2,3),Rational(2,3),Rational(-2,3)]
    assert I*Matrix([-2,-1])==Matrix([3,0]) and I*Matrix([-1,-1])==Matrix([1,1])
    counts=[([-1,0],49),([0,-1],45),([-1,-1],133),([0,0],94)];assert sum(n for pair,n in counts)==321
    increment=[-sum(n*d[0]**2 for d,n in counts),-sum(n*d[0]*d[1] for d,n in counts),-sum(n*d[1]**2 for d,n in counts)];assert increment==[-182,-133,-178]
    collision=[x+y for x,y in zip(minimal,increment)];assert collision==[Rational(-548,3),Rational(-400,3),Rational(-536,3)]
    closed=[x-y for x,y in zip(collision,reference)];assert closed==[-182,-134,-178]
    minimalclosed=[x-y for x,y in zip(minimal,reference)];assert minimalclosed==[0,-1,0]
    tangent=-3*321;assert tangent==-963
    def physical(a,p):x,y,z=a;return [x-y+z,p+x+2*y+z]
    oldpair=physical(closed,tangent);minimalpair=physical(minimalclosed,0);variation=physical(increment,tangent)
    assert oldpair==[-226,-1591] and minimalpair==[1,-2] and variation==[-227,-1589]
    assert [x+y for x,y in zip(minimalpair,variation)]==oldpair
    total=[12*x for x in oldpair];assert total==[-2712,-19092]
    inner=[2723+total[0]-10,19124+total[1]-28];assert inner==[1,4]
    current=[895+12-906,139-24-111];assert current==[1,4]
    return {'scope':'All36 supplied minimal lower charts and12 full L-period maps; printed321-degree frequency arithmetic. Missing original325-ray orders,3888 matrices,3852 contraction maps and global original assembly remain unreconstructed. Equal final rational sums do not certify that missing geometric ownership.', 'input':str(path.relative_to(ROOT)),'input_saved_checks':data['checks'],'current_lower_stars':records,'minimal_relative_matrix':I.tolist(),'minimal_negative_lift':list(map(str,minus)),'minimal_positive_lift':list(map(str,plus)),'minimal_pairings':list(map(str,minimal)),'reference_pairings':list(map(str,reference)),'reference_cube_frame':'exp(-2*tau_L*Log(p))*X^2*Vpt^3; inverse vector frame with divisor6F-2C1-C2; coefficient-zero-C0 frame multiplies byP^-6','boundary_class_map':'3*(1,0)=I*(-2,-1); collision minus reference negative degree=(1,1)=I*(-1,-1); fibre clutch e_R=(P/epsilon)*e_L','prescribed_exceptional_degree_frequencies':counts,'prescribed_intersection_increment':increment,'prescribed_collision_pairings':list(map(str,collision)),'prescribed_double_pairings':closed,'prescribed_tangent_increment':tangent,'current_minimal_pair_each':minimalpair,'prescribed_physical_variation_each':variation,'prescribed_old_pair_each':oldpair,'prescribed_old_total':total,'printed_old_inner_sum':inner,'current_input_inner_sum':current,'geometric_scope':'The full source/Cartier/relative-flow/cube-frame suppliers are current K111 lower,lower-transport,cube,surface-euler; actual original subdivision sequence remains required.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path,default=ROOT/'code/outputs/S6_SERIES_PUBLISH_K111_original_lower_comparison.json');args=parser.parse_args();out=calculate();args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(out,indent=2,default=int)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ['current_lower_stars']},indent=2,default=int))


if __name__=='__main__':main()
