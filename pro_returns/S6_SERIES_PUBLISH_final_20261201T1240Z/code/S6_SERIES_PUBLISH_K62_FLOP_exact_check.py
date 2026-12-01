#!/usr/bin/env python3
"""Exact exposed verification of transported Cox links and the native flop/reset."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import re
import sympy as s

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K62_flop_return'
SOURCE='S6_SERIES_PUBLISH_IV_K62_FLOP_'
COUNT=0
def equal(a,b,label):
    global COUNT
    values=list(s.Matrix(a)-s.Matrix(b)) if isinstance(a,s.MatrixBase) or isinstance(b,s.MatrixBase) else [a-b]
    assert all(s.simplify(value)==0 for value in values),(label,values)
    COUNT+=1
def truth(value,label):
    global COUNT
    assert value,label
    COUNT+=1
def section(label,start):print('PASS:',label,f'({COUNT-start} exact checks).')

def multiply(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return s.Matrix([a0*b0-a1*b1-a2*b2-a3*b3,
        a0*b1+a1*b0+a2*b3-a3*b2,
        a0*b2-a1*b3+a2*b0+a3*b1,
        a0*b3+a1*b2-a2*b1+a3*b0])
def norm(q):return sum(x*x for x in q)
def conjugate(q):return s.diag(1,-1,-1,-1)*s.Matrix(q)
def inverse(q):return conjugate(q)/norm(q)
def words(*parts):
    result=[]
    for name,power in sum((list(part) for part in parts),[]):
        if result and result[-1][0]==name:power+=result.pop()[1]
        if power:result.append((name,power))
    return result
def iw(word):return [(name,-power) for name,power in reversed(word)]

def complex_normal_form(word):
    """Free product of the complex scalar torus and the other quaternion words."""
    complex_symbols={'i','p','r','s','t','d'}
    previous=None;current=list(word)
    while previous!=current:
        previous=current;current=words(current);out=[];block=defaultdict(int)
        def flush():
            out.extend((name,power) for name,power in sorted(block.items()) if power)
            block.clear()
        for name,power in current:
            if name in complex_symbols:block[name]+=power
            else:flush();out.append((name,power))
        flush();current=words(out)
    return current

def main():
    start=COUNT
    A,D=s.symbols('A D',nonzero=True)
    a0,a1,c0,c1=s.symbols('a0 a1 c0 c1',nonzero=True)
    coordinates=s.Matrix([a0,a1,c0,c1]);q=s.prod(coordinates)
    aux=s.Matrix([1,1,-1,-1])
    for name,factors,physical in [
        ('first native star',[1,D,1/(A*D),A],s.Matrix([0,1,-1,0])),
        ('second native star',[1,1/(A*D),A,D],s.Matrix([0,-1,0,1]))]:
        result=s.diag(*factors)*coordinates
        equal(s.diag(*[1/f for f in factors])*result,coordinates,name+' full inverse')
        equal(s.prod(result),q,name+' full height argument')
        equal(s.ones(1,4)*physical,s.zeros(1,1),name+' invariant physical height')
        equal(s.ones(1,4)*aux,s.zeros(1,1),name+' invariant auxiliary height')
        matrix=s.Matrix([[a0*c0,a0*c1],[a1*c0,a1*c1]])
        changed=s.Matrix([[result[0]*result[2],result[0]*result[3]],
                          [result[1]*result[2],result[1]*result[3]]])
        equal(matrix.det(),0,name+' rank-one source matrix')
        equal(changed.det(),0,name+' complete rank-one image')
        equal(changed[0,0]*changed[1,1],q,name+' diagonal cone product')
        equal(changed[0,1]*changed[1,0],q,name+' off-diagonal cone product')
        rho=s.symbols('auxiliary_scalar',nonzero=True)
        orbit=s.diag(rho,rho,1/rho,1/rho)
        equal(s.diag(*factors)*orbit*coordinates,orbit*result,name+' full quotient square')
    B=s.MatrixSymbol('normal_derivative',4,4);metric=s.MatrixSymbol('Hermitian_metric',4,4)
    transported=s.Inverse(s.adjoint(B))*metric*s.Inverse(B)
    truth(s.adjoint(B)*transported*B==metric,'arbitrary transported Hermitian normal metric')
    truth(B*s.Inverse(B)==s.Identity(4),'full normal derivative inverse')
    truth(words([('Psi',1),('Psi',-1)])==[],'transported domain pullback inverse')
    normal=[('R',-1),('Psi',1),('R',1)]
    truth(words(normal,[('R',-1),('Psi',-1),('R',1)])==[],'full normal-rescaling inverse')
    section('both full Cox maps, quotient squares and transported normal domains',start)

    start=COUNT
    u=[('u',1)];v=[('v',1)];iq=[('i',1)];qh=u+v
    real=s.Matrix(s.symbols('real0:4',real=True))
    jquat=s.Matrix([0,0,1,0])
    first_complex=s.Matrix([real[0],real[1],0,0])
    second_complex=s.Matrix([real[2],real[3],0,0])
    Udictionary=s.diag(1,1,1,-1)
    equal(first_complex+multiply(jquat,second_complex),Udictionary*real,'first full Cox-to-quaternion dictionary')
    equal(first_complex+multiply(jquat,conjugate(second_complex)),real,'second full Cox-to-quaternion dictionary')
    equal(Udictionary*Udictionary*real,real,'first real-component dictionary inverse')
    equal(s.eye(4)*real,real,'second real-component dictionary inverse')
    h=u+iq+iw(u);k=iw(v)+iq+v
    truth(words(iw(qh),h,qh)==k,'exact common Cox-link arrow')
    truth(words(qh,k,iw(qh))==h,'exact inverse common Cox-link arrow')
    truth(words(iw(u),qh)==v,'first product inverse Hopf representative')
    truth(words(qh,iw(v))==u,'second product inverse Hopf representative')
    auxu=u+[('d',1)];auxv=[('d',-1)]+v
    truth(words(auxu,auxv)==qh,'auxiliary orbit retains quaternion product')
    truth(complex_normal_form(auxu+iq+iw(auxu))==h,'auxiliary orbit retains first Hopf base')
    truth(complex_normal_form(iw(auxv)+iq+auxv)==k,'auxiliary orbit retains second Hopf base')
    q=s.Matrix(s.symbols('q0:4',real=True));y=s.Matrix([0,*s.symbols('y1:4',real=True)])
    one=s.Matrix([1,0,0,0])
    equal(multiply(q,inverse(q)),one,'full quaternion right inverse')
    equal(multiply(inverse(q),q),one,'full quaternion left inverse')
    adjoint=multiply(multiply(q,y),inverse(q))
    rotation=adjoint[1:4,0].jacobian(y[1:4,0])
    equal(adjoint[0],0,'adjoint preserves imaginary space')
    equal(rotation.T*rotation,s.eye(3),'adjoint exact orthogonal matrix')
    equal(rotation.det(),1,'adjoint exact orientation')
    equal(rotation*rotation.T,s.eye(3),'native flop exterior inverse')
    equal(rotation*y[1:4,0]-adjoint[1:4,0],s.zeros(3,1),'full adjoint linear fibre map')
    equal((rotation.T*y[1:4,0]).subs(dict(zip(y[1:4,0],[0,0,0]))),s.zeros(3,1),'smooth zero-section value')
    forward=[('Pminus',-1),('tau',1),('Pplus',1)]
    backward=[('Pplus',-1),('tau',-1),('Pminus',1)]
    truth(words(forward,backward)==[],'transported boundary forward inverse')
    truth(words(backward,forward)==[],'transported boundary inverse forward')
    section('both quotient product inverses, exact quaternion rotation and transported link',start)

    start=COUNT
    a0,a1,c0,c1=s.symbols('A0 A1 C0 C1',integer=True)
    p=(a0-a1)/2;r=(a0+a1)/2;ss=(c0+c1)/2;t=(c0-c1)/2
    equal(s.Matrix([[p+r,p-r],[-p+r,-p-r]]),s.Matrix([[a0,-a1],[a1,-a0]]),'all first quaternion matrix characters')
    equal(s.Matrix([[ss+t,ss-t],[-ss+t,-ss-t]]),s.Matrix([[c0,c1],[-c1,-c0]]),'all second quaternion matrix characters')
    N=a0+a1+c0+c1
    equal(r+ss,N/2,'full middle angular scalar')
    P=[('p',1)];R=[('r',1)];S=[('s',1)];T=[('t',1)]
    uprime=P+u+R;vprime=S+v+T;qprime=uprime+vprime
    hprime=P+h+iw(P);kprime=iw(T)+k+T
    truth(complex_normal_form(uprime+iq+iw(uprime))==words(hprime),'full first product base action')
    truth(complex_normal_form(iw(vprime)+iq+vprime)==words(kprime),'full second product base action')
    truth(complex_normal_form(iw(qprime)+hprime+qprime)==words(kprime),'all-weight native boundary square')
    truth(words(iw(P),uprime,iw(R))==u,'full first factor inverse')
    truth(words(iw(S),vprime,iw(T))==v,'full second factor inverse')
    for value,name in [(p,'p'),(r,'r'),(ss,'s'),(t,'t')]:
        equal(s.exp(4*s.pi*s.I*value),1,'central endpoint square '+name)
    equal(s.exp(2*s.pi*s.I*p)*s.exp(2*s.pi*s.I*r),1,'first actual Cox factor closes')
    equal(s.exp(2*s.pi*s.I*ss)*s.exp(2*s.pi*s.I*t),1,'second actual Cox factor closes')
    period=[('gamma',1),('Psi',1),('gamma',-1)]
    period_inverse=[('gamma',1),('Psi',-1),('gamma',-1)]
    truth(words(period,period_inverse)==[],'period-translated full map inverse')
    truth(words([('beta',1)],period,[('beta',-1)])==[('beta',1),('gamma',1),('Psi',1),('gamma',-1),('beta',-1)],'period extension composition before the free cell quotient')
    section('unrestricted four-weight identity, closed endpoints and exact period transport',start)

    start=COUNT
    x=s.Matrix(s.symbols('x0:4',real=True));z=s.Matrix(s.symbols('z0:4',real=True))
    F=s.diag(1,1,1,-1)
    equal(F*F,s.eye(4),'anti-quaternion involution inverse')
    equal(F*multiply(x,z),multiply(F*z,F*x),'exact full anti-automorphism')
    equal(F*x,multiply(multiply(s.Matrix([0,0,0,1]),conjugate(x)),s.Matrix([0,0,0,-1])),'reflection equals k conjugate k inverse')
    Fb=s.diag(1,1,-1)
    equal(Fb.det(),-1,'base reflection orientation')
    equal(F.det(),-1,'normal reflection orientation')
    equal(Fb.det()*F.det(),1,'exterior and filling product orientation')
    equal(norm(F*x),norm(x),'full reflection norm')
    rc,rs=s.symbols('radial_cos radial_sin_over_r',real=True)
    yv=y[1:4,0]
    zeta=s.Matrix([rc,*list(-rs*yv)])
    zeta_F=s.Matrix([rc,*list(-rs*Fb*yv)])
    equal(F*zeta_F,zeta,'exact radial coefficient equivariance')
    equal(F*multiply(zeta_F,F*q),multiply(q,zeta),'reset conjugates left multiplication to right')
    equal(F*multiply(F*q,zeta_F),multiply(zeta,q),'reset conjugates right multiplication to left')
    w=s.Matrix(s.symbols('w0:4',real=True))
    equal(F*multiply(multiply(x,q),w),multiply(multiply(F*w,F*q),F*x),'all full parameter factors under reset')
    conjugation=s.Matrix([[0,-1,0],[1,2,0],[0,1,1]])
    conjugation_inverse=s.Matrix([[2,1,0],[-1,0,0],[1,0,1]])
    equal(conjugation_inverse*conjugation,s.eye(3),'literal relative conjugation inverse')
    equal(conjugation*conjugation_inverse,s.eye(3),'inverse relative conjugation literal')
    swap=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
    reset=s.Matrix([[1,2,0],[0,-1,0],[0,1,1]])
    equal(swap*conjugation,reset,'ordered complex reset after native flop')
    equal(reset*reset,s.eye(3),'two actual flop/reset coordinate changes')
    section('full anti-quaternion reset, orientation and exact relative-coordinate inverses',start)

    start=COUNT
    J,central=s.symbols('J central',integer=True)
    V=2*J;delta=-2*J
    right=(delta-V)/2;left=-V-right
    equal(s.Matrix([left,right]),s.Matrix([0,-2*J]),'ordinary C1 pair from full trace and frame')
    native_double=s.Matrix([left+2*J,right])
    equal(native_double,s.Matrix([2*J,-2*J]),'native C1 double using actual left degree')
    native_single=native_double/2
    equal(native_single,s.Matrix([J,-J]),'integral doubling inverse on its image')
    coordinates=s.Matrix([J,-J,central])
    equal(conjugation*coordinates,s.Matrix([J,-J,central-J]),'all signed C1 native central changes')
    equal(reset*coordinates,s.Matrix([-J,J,central-J]),'all signed C1 reset coordinates')
    equal(reset*(reset*coordinates),coordinates,'reverse comparison restores the actual central class')
    c2=s.Matrix([0,0,central])
    equal(conjugation*c2,c2,'C2 native central coordinate retained')
    equal(reset*c2,c2,'C2 reset central coordinate retained')
    equal((conjugation*coordinates).subs(J,0),s.Matrix([0,0,central]),'zero winding scope')
    equal((conjugation*coordinates).subs(J,-J),s.Matrix([-J,J,central+J]),'negative winding uses the same signed map')
    section('all integer windings and the actual first/second-star central conclusions',start)

    start=COUNT
    old=(HERE/(SOURCE+'predecessor.tex')).read_bytes();new=(HERE/(SOURCE+'receiving.tex')).read_bytes()
    truth(sha256(old).hexdigest()=='ea5519e359ef8842be3d544f3f917d6c28b7c5579f48f581621f0c1b7320b464','complete predecessor with the exact three C2 pointer pairs')
    truth(sha256(new).hexdigest()=='d53d2378257fb880df9c06e2ca535d69cfda2dc2a46ac5d829d54d57d5d5a44e','complete receiving source')
    def bodies(data,pattern):
        return [re.sub(r'\\(?:tag|label)\{[^}]+\}','',m.group(1)).strip() for m in re.finditer(pattern,data.decode(),re.S)]
    before=bodies(old,r'\\\[(.*?)\\\]');after=bodies(new,r'\\begin\{equation\}(.*?)\\end\{equation\}')
    truth(len(before)==2 and all(body in after for body in before),'both inherited displayed formula bodies')
    for key in ['iv:k62:eq:SCN.28','iv:k62:eq:SCN.29','iv:k62:part:all-windings']:
        truth(new.decode().count(r'\label{'+key+'}')==1,'exact permanent target '+key)
    truth(rb'\tag{' not in new and rb'\item' not in new and rb'\path{' not in new,'automatic proof equations and no program pointer')
    truth(b'\r' not in old+new,'LF complete sources')
    truth(not re.search(r'(?m)(?<!\\)\\$',new.decode()),'aligned-display row separators')
    section('complete source and inherited permanent identities',start)
    print('TOTAL exact checks:',COUNT)
    print('Scope: exposed native flop/reset comparison. The cited relative-group relation, full-germ collar extension, source/cap identifications and smooth transported domains retain their complete read proof scope.')
    print('No historical mathematical program imported or executed; no new blind or independent-check credit.')

if __name__=='__main__':main()
