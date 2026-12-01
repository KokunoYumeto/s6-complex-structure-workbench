#!/usr/bin/env python3
"""Recover the printed eleven-chart moving subatlas from explicit lower cones.

The input is the12 printed zero lower cones, their3 displayed regularizing
rays and6 specified sum-of-ray source-band subdivisions. All are literal
original-lattice data. This computes a complete local marked moving star
and its coefficient/intersection/cap maps. It does not recover the missing
420-cone global parent,143270-cone endpoint output or their chart identifiers.
"""
from pathlib import Path
import argparse
import json
from sympy import Matrix,zeros,symbols,cancel,diag

ROOT=Path(__file__).resolve().parents[1]


def calculate():
    A=(0,0,0,1);B1=(-1,0,0,1);B2=(-2,-1,0,1);B3=(-1,-1,0,1)
    U=[(*v,1,0) for v in [(0,0),(-5,0),(-10,-3),(-13,-6),(-8,-6),(-3,-3)]]
    raw=[(A,B1,U[1],U[2])]+[(A,B1,(-10-k,-3-k,1,0),(-11-k,-4-k,1,0)) for k in range(3)]+[(A,B1,U[3],B2)]+[(A,B3,(-13+k,-6,1,0),(-12+k,-6,1,0)) for k in range(5)]+[(A,B3,U[3],B2),(A,B3,U[4],U[5])]
    matrix=lambda c:Matrix.hstack(*map(Matrix,c))
    fan=[(c[1],c[0],c[2],c[3]) if matrix(c).det()<0 else c for c in raw]
    assert [matrix(c).det() for c in fan]==[3]+[1]*10+[2]
    history=[]
    def stellar(ray,kind):
        nonlocal fan
        out=[];changes=[]
        for c in fan:
            M=matrix(c);column=M.inv()*Matrix(ray)
            if min(column)<0 or sum(1 for x in column if x>0)<2:out.append(c);continue
            children=[]
            for i,x in enumerate(column):
                if x<=0:continue
                cc=list(c);cc[i]=ray;cc=tuple(cc);N=matrix(cc)
                assert N.det()>0 and M*(M.inv()*N)==N
                children.append({'replaced_column':i,'determinant':int(N.det())});out.append(cc)
            changes.append({'parent':c,'barycentric':list(map(str,column)),'children':children,'character_map_rule':'The parent-coordinate matrix is the identity with the indicated column replaced by this barycentric vector; pull back each parent character by that matrix.'})
        assert changes
        fan=out;history.append({'kind':kind,'ray':ray,'changes':changes})
    for v in [(-9,-2,1,1),(-7,-1,1,1),(-6,-5,1,1)]:stellar(v,'printed lower regularization')
    assert len(fan)==22 and all(matrix(c).det()==1 for c in fan)
    # These are A+v, then A+(A+v), in the boundary rays with ell<0.
    cuts=[(-13,-6,1,1),(-13,-6,1,2),(-13,-6,1,3),(-12,-5,1,1),(-12,-5,1,2),(-11,-4,1,1)]
    for v in cuts:stellar(v,'source-band edge blowup')
    assert all(matrix(c).det()==1 for c in fan)
    T=Matrix([[1,0,8,1],[0,1,6,1],[0,0,1,0],[0,0,0,1]]);Ti=T.inv();delta=Matrix([-1,0,0,0]);assert T*Ti==Ti*T==Matrix.eye(4) and T*delta==delta
    assert {tuple(T*Matrix(v)) for v in [B2,B3]}=={A,B1}
    records=[];orders={};edges=set();face_counts=[0,0]
    for c in fan:
        M=matrix(c);inverse=M.inv();weights=inverse*delta
        face={v for v,w in zip(c,weights) if w!=0}
        if face not in [{A,B1},{B2,B3}]:continue
        second=face=={B2,B3};face_counts[int(second)]+=1;H=T if second else Matrix.eye(4);aligned=[tuple(H*Matrix(v)) for v in c]
        negative=Matrix([[1,-2 if second else -1,1,1]]);positive=Matrix([[-1,1 if second else 2,0,0]])
        source=[];coeff=[]
        for v,w in zip(aligned,weights):
            d=(int((negative*Matrix(v))[0]),int((positive*Matrix(v))[0]))
            if w==-1:assert d==(1,0)
            elif w==1:assert d==(0,1)
            else:
                assert w==0;q=(v[1],v[2]);source.append(q);coeff.append(d)
                assert q not in orders or orders[q]==d;orders[q]=d
        assert len(source)==2 and abs(Matrix.hstack(*map(Matrix,source)).det())==1
        ell=[v[1]+3*v[2]+v[3] for v in c]
        assert not min(ell)<0<max(ell)
        band=1 if min(ell)>=0 else 2
        source_x=[v[1]+band*(3*v[2]+v[3]) for v in c]
        source_y=[-v[1]+(1-band)*(3*v[2]+v[3]) for v in c]
        assert min(source_x+source_y)>=0 and [x+y for x,y in zip(source_x,source_y)]==[3*v[2]+v[3] for v in c]
        original_rows=Matrix([[0,1,3,1],[0,1,3*band,band],[0,-1,3*(1-band),1-band]])
        carried_rows=original_rows*H.inv()
        assert carried_rows*H==original_rows
        assert [int((carried_rows*Matrix(v))[0]) for v in aligned]==ell
        assert [int((carried_rows*Matrix(v))[1]) for v in aligned]==source_x
        assert [int((carried_rows*Matrix(v))[2]) for v in aligned]==source_y
        if second:assert carried_rows==Matrix([[0,1,-3,0],[0,1,3*band-6,band-1],[0,-1,9-3*band,2-band]])
        edges.add(tuple(sorted(source)))
        graph_row=[x-2*v[2] for x,v in zip(source_x,c)]
        records.append({'face':'zero after T0' if second else 'infinity','original_rays':c,'inverse':inverse.tolist(),'aligned_rays':aligned,'physical_weights':list(weights),'negative_row':list(negative),'positive_row':list(positive),'source_rays':source,'divisor_orders':coeff,'source_band':band,'original_source_rows':original_rows.tolist(),'source_rows_on_aligned_rays':carried_rows.tolist(),'source_x_orders':source_x,'source_y_orders':source_y,'point_graph_row':graph_row,'point_graph_mixed':min(graph_row)<0<max(graph_row),'full_units':['c_q*f0/eta','eta/f0'] if second else ['c_q/eta','eta']})
    assert face_counts==[7,4] and len(records)==11
    rays=[(1,0)]+[(j,1) for j in range(3,-7,-1)]+[(-1,0)]
    assert set(orders)==set(rays) and edges=={tuple(sorted((a,b))) for a,b in zip(rays,rays[1:])}
    assert all(Matrix.hstack(Matrix(a),Matrix(b)).det()==1 for a,b in zip(rays,rays[1:]))
    assert orders[(1,0)]==orders[(-1,0)]==(0,0)
    dm=[orders[r][0] for r in rays[1:-1]];dp=[orders[r][1] for r in rays[1:-1]]
    assert dm==[-4,-4,-4,-4,-4,-5,-6,-5,-4,-3] and dp==[5,5,5,5,5,5,4,3,2,1]
    intersection=zeros(10)
    for i in range(10):
        intersection[i,i]=-1 if i in [0,9] else -2
        if i:intersection[i,i-1]=intersection[i-1,i]=1
        assert Matrix(rays[i])+Matrix(rays[i+2])+intersection[i,i]*Matrix(rays[i+1])==zeros(2,1)
    assert intersection*Matrix([1]*10)==zeros(10,1) and intersection.rank()==9
    products=[(Matrix(a).T*intersection*Matrix(b))[0] for a,b in [(dm,dm),(dm,dp),(dp,dp)]];assert products==[-5,2,-4]
    chronology=[];chain=list(rays)
    for v in [(3,1),(2,1),(1,1),(-6,1),(-5,1),(-4,1),(-3,1),(-2,1),(-1,1)]:
        i=chain.index(v);left,right=chain[i-1],chain[i+1];assert tuple(x+y for x,y in zip(left,right))==v
        degree=[orders[v][k]-orders[left][k]-orders[right][k] for k in range(2)]
        chronology.append({'left':left,'removed':v,'right':right,'exceptional_coefficients':degree});chain.pop(i)
    assert chain==[(1,0),(0,1),(-1,0)]
    em=[r['exceptional_coefficients'][0] for r in chronology];ep=[r['exceptional_coefficients'][1] for r in chronology]
    assert em==[0,0,0,1,1,1,-1,-1,0] and ep==[0,0,0,-1,-1,-1,-1,0,0]
    assert [-sum(v*v for v in em),-sum(x*y for x,y in zip(em,ep)),-sum(v*v for v in ep)]==products
    hminus,hplus=orders[(0,1)];assert (hminus,hplus)==(-4,5)
    x2=products[0]+2*hminus;xy=-products[1]-hminus-hplus;y2=products[2]+2*hplus
    assert [x2,xy,y2]==[-13,-3,6]
    c1=x2+2*xy+y2;c2=xy;p1=-3*len(chronology);assert [c1,c2,p1]==[-13,-3,-27]
    P,p,X,Y,cq,eta,f=symbols('P p X Y cq eta f',nonzero=True)
    uminus=p*X/Y;uplus=Y**2/X;z=1/Y;ainf=P*cq/eta*uminus;cinf=eta*uplus
    assert cancel(z*ainf*cinf-P*p*cq)==0
    uA=p*Y;u2=Y/X;u3=X/Y**2;Z=P**6*uA;a0=P**-3*cq*f/eta*u3;c0=eta*P**-2/f*u2
    assert cancel(Z*a0*c0-P*p*cq)==0
    Xt=P**8*p*f*X;Yt=P**6*p*Y;Vt=eta/Xt
    assert cancel(c0-Z*Vt)==0 and cancel(a0-P*p*cq/(Z**2*Vt))==0
    Xm=P**8*p*X;Ym=P**6*p*Y
    assert cancel(Xt-f*Xm)==0 and cancel(Xm-Xt/f)==0 and Yt==Ym
    assert cancel(a0-(cq*f/eta)*P*p*Xm/Ym**2)==0 and cancel(a0-(cq/eta)*P*p*Xt/Yt**2)==0
    assert cancel(c0-(eta/f)*Ym/Xm)==0 and cancel(c0-eta*Yt/Xt)==0
    assert cancel((Xt/(P**8*p*f))-X)==0 and cancel(Yt/(P**6*p)-Y)==0
    Xp,Yp=symbols('Xprime Yprime',nonzero=True)
    Xi=Xp/(P**8*p*f);Yi=Yp/(P**6*p)
    for j in [1,2]:
        xj=P**(3*j-6)*p**(j-1)*Yp;yj=P**(9-3*j)*p**(2-j)/Yp
        assert cancel(P**(3*j)*p**j*Yi-xj)==0
        assert cancel(P**(3*(1-j))*p**(1-j)/Yi-yj)==0
        assert cancel(xj*yj-P**3*p)==0
        assert cancel(P**(6-3*j)*p**(1-j)*xj-Yp)==0
    assert cancel(eta/Xi-P**8*p*f*(eta/Xp))==0
    for basis in Matrix.eye(4).tolist():
        a,b,c,d=basis;row=Matrix([basis])*Ti
        assert cancel(Xi**a*Yi**b*P**c*p**d-f**(-a)*Xp**row[0]*Yp**row[1]*P**row[2]*p**row[3])==0
    zz,ww=symbols('Z Zbar',nonzero=True);G0=Matrix([[1,-zz],[ww,1]]);G1=Matrix([[1/ww,-1],[1,1/zz]])
    assert G1*diag(ww,zz)==G0 and (G0*G0.inv()-Matrix.eye(2)).applyfunc(cancel)==zeros(2)
    alpha,alphabar,beta,betabar=symbols('alpha alphabar beta betabar',nonzero=True)
    YZ=Matrix([[zz*ww,zz],[ww,1]])/(1+zz*ww);D=diag(alpha,1);Dstar=diag(alphabar,1)
    image=D*YZ*Dstar;image=image/image.trace();target=Matrix([[alpha*alphabar*zz*ww,alpha*zz],[alphabar*ww,1]])/(1+alpha*alphabar*zz*ww)
    assert (image-target).applyfunc(cancel)==zeros(2)
    back=D.inv()*image*Dstar.inv();back=back/back.trace();assert (back-YZ).applyfunc(cancel)==zeros(2)
    TZ=Matrix([[1,-ww],[zz,1]]);TaZ=Matrix([[1,-alphabar*ww],[alpha*zz,1]])
    G=TaZ*diag(1/(alpha*beta),betabar)*TZ.inv();Gi=TZ*diag(alpha*beta,1/betabar)*TaZ.inv()
    assert (G*Gi-Matrix.eye(2)).applyfunc(cancel)==zeros(2) and (Gi*G-Matrix.eye(2)).applyfunc(cancel)==zeros(2)
    crossing=[i for i,r in enumerate(records) if r['point_graph_mixed']];assert crossing==[0,3,4,5,6,7,10]
    return {'scope':'Explicit local eleven-chart model from printed lower cones and six specified band cuts. No recovery of original420/143270 global arrays or their chart IDs/period compatibility.', 'input_raw_lower_cones':raw,'stellar_maps':history,'full_alignment':T.tolist(),'inverse_alignment':Ti.tolist(),'full_period':'T0:(X,Y,P,p)->(P^8*p*f0*X,P^6*p*Y,P,p); Vpt->P^-8*p^-1*f0^-1*Vpt','inverse_period':'(Xprime,Yprime,P,p)->(P^-8*p^-1*f0^-1*Xprime,P^-6*p^-1*Yprime,P,p); Vptprime->P^8*p*f0*Vptprime','native_infinity_map':'u_minus=pX/Y,u_plus=Y^2/X,z=Y^-1; a_infinity=P*cq/eta*u_minus,c_infinity=eta*u_plus; inverse u_minus=eta/(P*cq)*a_infinity,u_plus=eta^-1*c_infinity, X=u_plus^-1*z^-2,Y=z^-1,p=u_minus*u_plus*z','native_zero_map':'uA=pY,u2=Y/X,u3=X/Y²; Z=P^6*uA,a0=P^-3*cq*f0/eta*u3,c0=eta*P^-2*f0^-1*u2; inverse uA=P^-6*Z,u2=P²*f0/eta*c0,u3=P³*eta/(cq*f0)*a0; X=u2^-2*u3^-1,Y=u2^-1*u3^-1,p=uA*u2*u3','base_inverse_scope':'On the original protected P-nonzero collar recover q=Z*a0*c0=z*a_infinity*c_infinity, then P,p from the exact inverse (s,q) source map with determinant -P*Jts; evaluate every unit at that recovered point. Torus inverse characters have their stated coordinate localizations.','source_overlap':'z=Z^-1; a_infinity=Z*a_zero; c_infinity=Z*c_zero; q=Z*a_zero*c_zero','inverse_source_overlap':'Z=z^-1; a_zero=z*a_infinity; c_zero=z*c_infinity','point_modules':'Vpt=-P^(-2j)*E*Apt=P^(-2j)*c^-1*E*Cpt=P^(-2j-2)*(x-P^2)*EO*CO; j=1,2 on their stated source charts','normal_coordinate_dictionary':{'monomial_alignment':'Xtilde=P^8*p*X; Ytilde=P^6*p*Y','full_alignment':'Xprime=f0*Xtilde; Yprime=Ytilde','inverse_alignment':'Xtilde=f0^-1*Xprime; Ytilde=Yprime','zero_native_a':'a0=(cq*f0/eta)*P*p*Xtilde/Ytilde^2=(cq/eta)*P*p*Xprime/Yprime^2','zero_native_c':'c0=(eta/f0)*Ytilde/Xtilde=eta*Yprime/Xprime','row_unit_convention':'NS.23 rows on aligned rays use monomial Xtilde,Ytilde and residual units(cq*f0/eta,eta/f0).'},'character_pullback':{'inverse':'X^a Y^b P^c p^d = f0^(-a) Xprime^a Yprime^b P^(c-8a-6b) p^(d-a-b)','forward':'Xprime^a Yprime^b P^c p^d = f0^a X^a Y^b P^(c+8a+6b) p^(d+a+b)','source_functions':'x_j=P^(3j-6)*p^(j-1)*Yprime; y_j=P^(9-3j)*p^(2-j)/Yprime; j=1,2','source_inverse':'Yprime=P^(6-3j)*p^(1-j)*x_j; x_j*y_j=P^3*p','point_inverse':'Vpt=P^8*p*f0*Vptprime; Vptprime=eta/Xprime','scope':'Original source rows act on original cones. On the four T0-aligned cones multiply every row by T^-1 and retain the full f0 character factor. The source rows have f0 exponent zero because their X exponent is zero.'},'cap_boundary':{'inclusion':'iota(Z,q_H)=(Y_Z,q_H), Y_Z rank one, |q_H|=1, q=0, P nonzero','equality':'Chat_theta o iota = iota o Cpartial_theta','Cpartial':'(Z,q_H)->(alpha*Z, G_theta(Z)q_H/||G_theta(Z)q_H||)','ball_boundary':'Psi_D(Y_Z)=Y_(alpha Z); Psi_(D^-1) is its inverse','normal_inverse':'G^-1=T_Z diag(alpha*beta,1/conj(beta)) T_(alpha Z)^-1, evaluated after the source inverse','square':'B=(Cpartial)^-1 N; Chat o iota o B=iota o N','inverse_square':'B^-1 o iota^-1 o Chat^-1 o iota=N^-1 on the rank-one boundary'},'native_source_rays':rays,'charts':records,'point_graph_mixed_charts':crossing,'point_graph_scope':'These seven affine charts require additional point-ideal blowups to give the full ambient interior graph. The own-cap map uses the full P-nonzero exterior derivative and its interior divisor bundle; no full graph lift is asserted.','divisor_coefficients':[dm,dp],'intersection_matrix':intersection.tolist(),'normal_products':products,'section_pairings':[hminus,hplus],'contractions':chronology,'exceptional_coefficients':[em,ep],'positive_line_classes':'x=h+Dminus; y=-h-Dplus; h²=u²=0, h*u=1, E_i*E_j=-delta_ij','positive_line_products':[x2,xy,y2],'c1_squared_c2_tangent_p1':[c1,c2,p1],'physical_local_moving_pair':[c1-c2,p1+c1-4*c2],'cap_map_scope':'Full K111 NS.23a/NC.17 derivative, NC.18 other-chart equality, NC.19 direct/inverse cap square, NC.20 oriented five-dimensional bundle bordism, substituted by these exact eleven coefficient charts; original global assembly remains open.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path,default=ROOT/'code/outputs/S6_SERIES_PUBLISH_K111_original_moving_star.json');args=parser.parse_args();out=calculate()
    args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(out,indent=2,default=int)+'\n')
    print(json.dumps({'status':'PASS','charts':len(out['charts']),'source_rays':out['native_source_rays'],'normal_divisors':out['divisor_coefficients'],'normal_products':out['normal_products'],'section_pairings':out['section_pairings'],'contractions':len(out['contractions']),'exceptional_coefficients':out['exceptional_coefficients'],'positive_line_products':out['positive_line_products'],'c1_squared_c2_tangent_p1':out['c1_squared_c2_tangent_p1'],'physical_local_moving_pair':out['physical_local_moving_pair'],'scope':out['scope']},indent=2,default=int))


if __name__=='__main__':main()
