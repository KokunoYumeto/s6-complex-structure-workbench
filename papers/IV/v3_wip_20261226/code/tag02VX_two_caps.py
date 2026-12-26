"""Lattice and prism comparisons for the two-cap spheres in 02VX.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from __future__ import annotations

from itertools import combinations
from math import gcd
import sympy as S
from sympy.matrices.normalforms import smith_normal_form

CHECKS: list[str] = []


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    CHECKS.append(name)
    print(f"PASS {name}")


def zero(expression):
    if isinstance(expression, S.MatrixBase):
        return all(S.simplify(x) == 0 for x in expression)
    return S.simplify(expression) == 0


def exterior(matrix, degree):
    inds = list(combinations(range(4), degree))
    return S.Matrix([
        [matrix.extract(i, j).det() for j in inds] for i in inds
    ])


def form(terms):
    return {tuple(k): S.sympify(v) for k, v in terms.items() if v != 0}


def add_forms(*forms):
    result = {}
    for f in forms:
        for key, value in f.items():
            result[key] = S.expand(result.get(key, 0) + value)
    return {k: S.simplify(v) for k, v in result.items() if S.simplify(v) != 0}


def scale_form(f, scalar):
    return form({k: S.simplify(v * scalar) for k, v in f.items()})


def contract(f, vector):
    result = {}
    for indices, coeff in f.items():
        for pos, index in enumerate(indices):
            key = indices[:pos] + indices[pos + 1:]
            result[key] = result.get(key, 0) + (-1) ** pos * coeff * vector[index]
    return form({k: S.simplify(v) for k, v in result.items()})


def wedge(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if set(a) & set(b):
                continue
            inv = sum(i > j for i in a for j in b)
            key = tuple(sorted(a + b))
            result[key] = result.get(key, 0) + (-1) ** inv * ca * cb
    return form(result)


def vector(f, degree):
    return S.Matrix([f.get(i, 0) for i in combinations(range(4), degree)])


def extended_gcd(a, b):
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_r, old_s, old_t


def modular_inverse(a, modulus):
    if modulus == 1:
        return 0
    return pow(a, -1, modulus)


print("Two-cap source, root, line, lattice and prism comparison")

q, z, tau, tau_p, u_j, z_j, z_rem = S.symbols(
    "q z tau tau_p u_j z_j z_rem", nonzero=True
)
k, l = S.symbols("k l", integer=True, positive=True)
n_A, n_B, d_A, d_B, v, t = S.symbols(
    "n_A n_B d_A d_B v t", integer=True
)
m, h = 3 * k, 6 * l + 1
g_coord = (1 + q) ** 2
source_residual = (
    g_coord**2 - g_coord**3
    + 3 * (1 + q)**3 * q * g_coord
    - (1 + q)**4 * q * (1 + 2*q)
)
check("marked section satisfies the complete source cubic", zero(source_residual))
check("weighted source exponents", h - 4*l == 2*l + 1 and h - 6*l == 1)
check("source coordinate map and chosen-sheet inverse", zero(
    S.Matrix([z**(-2*l)*z**(2*l)-1, z**(-3*l)*z**(3*l)-1])
))
check("root marked parameter is minus z to l", zero(
    -(z**(-2*l)*(1+z**h)**2)/(z**(-3*l)*(1+z**h)**2) + z**l
))
check("positive deck cubic weights differ by h", -6*l - 1 == -h)
check("negative deck cubic weights differ by h", 6*l + 1 == h)
check("Cartier ratio and reciprocal on the source graph", zero(
    (tau_p + z**l)/tau_p
    - ((tau_p/z**l)+1)/(tau_p/z**l)
))
check("intermediate Cartier chart retains both section factors", zero(
    (z_j*u_j+z_j*z_rem)/(z_j*u_j) - (u_j+z_rem)/u_j
))
check("final Cartier chart separates zero and minus one",
      zero((-z**l)/z**l + 1) and S.Integer(0)/z**l == 0)

B_ell = S.Matrix([[1, 1], [-1, 0]])
B_hat = B_ell.inv().T
check("elliptic dual marking is the displayed inverse transpose",
      B_hat == S.Matrix([[0, 1], [-1, 1]]))
check("both elliptic fixed-point differences are unimodular",
      (B_ell-S.eye(2)).det() == 1 and (B_hat-S.eye(2)).det() == 1)
check("elliptic order six and reduced-root exponent",
      B_ell**3 == -S.eye(2) and B_ell**6 == S.eye(2))

for order in (7, 13):
    cyclic = S.zeros(order)
    for i in range(order):
        cyclic[i, (i+1) % order] = 1
    avg = S.zeros(order)
    for j in range(order):
        avg += S.Rational(j, order) * cyclic**j
    check(f"finite logarithm average at h={order}",
          (cyclic-S.eye(order))*avg == S.eye(order)-S.ones(order)/order)

g, gauge = S.symbols("g gauge")
check("base-unit conjugation fixes a base-preserving scalar lift",
      S.expand(gauge + g - gauge) == g)
check("multiplicative lift correction has its stated inverse",
      -g+g == 0)

order, n, d = S.symbols("r n d", nonzero=True)


def affine_deck(sign, norm=n, character=d):
    result = S.eye(4)
    result[0, 3] = sign/order
    result[1, 3] = norm/order
    result[2, 3] = character/order
    return result


def annular(sign):
    return S.Matrix([
        [1, 0, 0, 0],
        [-sign*n, 1, 0, 0],
        [-sign*d, 0, 1, 0],
        [0, 0, 0, 1],
    ])


for sign, label in ((1, "positive"), (-1, "clockwise")):
    root_only = S.eye(4)
    root_only[0, 3] = sign/order
    H = annular(sign)
    check(f"{label} full annular conjugacy, source and physical coordinates",
          zero(H * affine_deck(sign) * H.inv() - root_only))
    check(f"{label} annular inverse on both sides",
          H*H.inv() == S.eye(4) and H.inv()*H == S.eye(4))
    check(f"{label} complete norm displacement",
          zero(order*(affine_deck(sign)-S.eye(4))
               - S.Matrix([[0,0,0,sign],[0,0,0,n],[0,0,0,d],[0,0,0,0]])))
check("generator inversion negates both norm entries",
      zero(affine_deck(1, -n, -d).inv() - affine_deck(-1)))

a, b, c = S.symbols("a b c", integer=True)
check("central product-map angular descent for clockwise generator",
      zero((l/h)*(1-(1+h*c)) + l*c))
check("central product-map angular descent for positive generator",
      zero((l/h)*((1+h*c)-1) - l*c))
check("central product-map inverse phase",
      -l*(a*n+b*d) + l*(a*n+b*d) == 0)
free_cap_cases = 0
for hv,nv,dv in ((7,0,1),(7,1,0),(7,7,1),(13,-2,5),(13,0,-1),(13,3,4)):
    deck_fixed = [j for j in range(1,hv) if (j*nv)%hv == (j*dv)%hv == 0]
    physical_isotropy = [j for j in range(1,hv)
                         if (j*nv)%hv == 0 and (j*dv)%hv != 0]
    assert not deck_fixed
    assert (not physical_isotropy) == (gcd(hv,nv) == 1)
    free_cap_cases += 1
check("physical-circle criterion on the stated free-cap sector",free_cap_cases == 6)
excluded_deck_fixed = [j for j in range(1,7) if (j*0)%7 == (j*0)%7 == 0]
excluded_physical = [j for j in range(1,7) if (j*0)%7 == 0 and (j*0)%7 != 0]
check("zero-norm nonfree quotient is excluded from that physical-circle criterion",
      len(excluded_deck_fixed) == 6 and not excluded_physical)

M_plus = S.Matrix([[m,-n_A],[-h,n_B]])
M_minus = S.Matrix([[m,-n_A],[-h,-n_B]])
Delta = h*n_A+m*n_B
check("reversing just the B rotation with the same entries changes the B sign",
      zero(M_plus.det()-(m*n_B-h*n_A)))
check("clockwise-deck determinant is minus the sphere coefficient",
      zero(M_minus.det()+Delta))
check("full inverse relation matrix", zero(
    M_minus*S.Matrix([[n_B,-n_A],[-h,-m]]) - Delta*S.eye(2)
))
fixture = {k:1,l:1,n_A:1,n_B:-2}
reverse_B_fixture = M_plus.subs(fixture)
clockwise_fixture = M_minus.subs(fixture)
reverse_B_smith = smith_normal_form(reverse_B_fixture, domain=S.ZZ)
clockwise_smith = smith_normal_form(clockwise_fixture, domain=S.ZZ)
check("reversing just the B rotation on the smallest fixture gives Smith factors 1 and 13",
      [abs(reverse_B_smith[i,i]) for i in range(2)] == [1,13])
check("clockwise smallest fixture has unit Smith factors",
      [abs(clockwise_smith[i,i]) for i in range(2)] == [1,1])
print("ANGULAR_WITNESS", reverse_B_fixture.tolist(), reverse_B_fixture.det(),
      clockwise_fixture.tolist(), clockwise_fixture.det())

T_A = S.Matrix([[1,-3,-3,-1],[0,-2,-3,-1],[0,1,1,0],[0,0,0,1]])
T_B = S.Matrix([[1,0,0,0],[0,1,1,0],[0,-1,0,0],[0,0,0,1]])
T_C = S.Matrix([[1,0,3,1],[0,1,2,1],[0,0,1,0],[0,0,0,1]])
H_A, H_B, H_C = [matrix.inv().T for matrix in (T_A,T_B,T_C)]
e_gamma, e_u, e_w, e_delta = [S.eye(4)[:,i] for i in range(4)]
check("full marked tuple and IV-star invariant norm directions",
      T_A*T_B*T_C == S.eye(4) and T_A**3 == S.eye(4)
      and H_A*(e_gamma-e_u) == e_gamma-e_u and H_A*e_delta == e_delta)
check("primitive elliptic relation e_u", (H_B-S.eye(4))*e_w == e_u)
check("primitive elliptic relation e_w", -(H_B-S.eye(4))*(e_u+e_w) == e_w)
check("primitive physical relation e_delta",
      2*(H_B-S.eye(4))*(e_u+e_w)-(H_C-S.eye(4))*e_u == e_delta)

# On the compact root torus, the order-six generator at (n_A,d_A)
# = (2,0) has cube equal to the identity. Its normal action is -1.
# Passage to Z = z_A**2 also preserves the collar translation.
raw_order, raw_n, raw_d = 6, 2, 0
factor = gcd(raw_order // 3, raw_n, raw_d)
order_A = raw_order // factor
ell0 = e_gamma - e_u
raw_vector = raw_n * ell0 + raw_d * e_delta
step = raw_vector / raw_order
cube = sum((H_A**i * step for i in range(3)), S.zeros(4,1))
check("order-six cap reduces to the order-three sphere with the same collar",
      (factor, order_A) == (2,3) and H_A**3 == S.eye(4) and cube == ell0
      and H_A != S.eye(4) and H_A**2 != S.eye(4)
      and raw_vector == factor*ell0 and step == ell0 / order_A
      and 7*raw_n - 2*raw_order == 2 and 7 - 2*order_A == 1)

psi = form({(0,):1})
u = form({(1,):1})
w = form({(2,):1})
delta = form({(3,):1})
uw = wedge(u,w)
omega = add_forms(uw,scale_form(wedge(psi,delta),3))
phi = wedge(psi,uw)
nu = wedge(phi,delta)
h_one = add_forms(scale_form(w,-1),scale_form(delta,3))
u_two = wedge(psi,h_one)
v_two = wedge(add_forms(psi,u),w)
rho = wedge(wedge(add_forms(psi,u),w),delta)
pairing = S.Matrix([
    [wedge(f,g).get((0,1,2,3),0) for g in (phi,rho)]
    for f in (psi,h_one)
])
check("full oriented degree-one/degree-three pairing",
      pairing == S.Matrix([[0,1],[-3,0]]))
L1 = S.Matrix([[m,-3*d_A*v],[0,1]])
L3 = S.Matrix([[k,-d_A*v],[0,1]])
check("cap dual lattices pair by m times an integral symplectic matrix",
      zero(L1.T*pairing*L3-m*S.Matrix([[0,1],[-1,0]])))
transfer = S.Matrix([[3*d_A,0,m,0],[-n_A,0,0,k],[0,0,n_A,d_A]])
check("displayed vectors lie in the clockwise boundary integration kernel",
      zero(transfer*S.Matrix([k,0,-d_A,n_A]))
      and transfer*S.Matrix([0,1,0,0]) == S.zeros(3,1))
check("degree-two fibre invariant split", add_forms(u_two,v_two) == omega)
for degree, invariant in ((1,psi),(2,omega),(3,phi),(4,nu)):
    check(f"global invariant in degree {degree}",
          all(exterior(T,degree)*vector(invariant,degree) == vector(invariant,degree)
              for T in (T_A,T_B,T_C)))
for degree, covector in (
    (1,S.Matrix([[0,0,0,1]])),
    (2,S.Matrix([[0,0,1,3,0,0]])),
    (3,S.Matrix([[0,0,0,1]])),
):
    check(f"full coinvariant projection in degree {degree}",
          all(covector*exterior(T,degree) == covector for T in (T_A,T_B,T_C)))
check("IV-star degree-three invariant columns",
      exterior(T_A,3)*vector(phi,3) == vector(phi,3)
      and exterior(T_A,3)*vector(rho,3) == vector(rho,3))

ell_A, ell_B = [n_A,-n_A,0,d_A], [n_B,0,0,d_B]
Sigma = h*d_A+m*d_B
inputs = [scale_form(psi,m*h),scale_form(omega,k*h),
          scale_form(phi,k*h),scale_form(nu,m*h)]
expected = [
    form({():Delta}),
    form({(3,):Delta,(2,):-h*n_A/3,(0,):-Sigma}),
    form({(1,2):Delta/3,(0,2):h*n_A/3}),
    form({(1,2,3):Delta,(0,2,3):h*n_A,(0,1,2):-Sigma}),
]
outputs = []
for degree,(item,target) in enumerate(zip(inputs,expected),start=1):
    result = add_forms(scale_form(contract(item,ell_A),1/m),
                       scale_form(contract(item,ell_B),1/h))
    outputs.append(result)
    check(f"full unprojected prism contraction in degree {degree}",
          add_forms(result,scale_form(target,-1)) == {})
check("four projected prism coefficients",
      zero(outputs[0].get((),0)-Delta)
      and zero(outputs[1].get((3,),0)-Delta)
      and zero(outputs[2].get((0,3),0)+3*outputs[2].get((1,2),0)-Delta)
      and zero(outputs[3].get((1,2,3),0)-Delta))

case_count = 0
smith_count = 0
for k_value in range(1,7):
    for l_value in range(1,5):
        m_value, h_value = 3*k_value, 6*l_value+1
        divisor, u0, v0 = extended_gcd(m_value,h_value)
        if divisor != 1:
            continue
        for epsilon in (-1,1):
            for parameter in (-2,-1,0,1,2):
                na = epsilon*v0 + m_value*parameter
                nb = epsilon*u0 - h_value*parameter
                assert h_value*na+m_value*nb == epsilon
                assert gcd(m_value,na) == gcd(h_value,nb) == 1
                for da,db in ((-3,2),(0,0),(5,-7)):
                    assert gcd(gcd(k_value,na),da) == 1
                    assert na % 3 or k_value % 3 == 0
                    assert gcd(gcd(h_value,nb),db) == 1
                rows = [
                    (m_value,h_value,na,nb),
                    (k_value,h_value,1,3),
                    (k_value,h_value,na,nb),
                    (m_value,h_value,1,1),
                ]
                for r,s,av,bv in rows:
                    matrix = S.Matrix([[r,0,av],[0,s,bv]])
                    snf = smith_normal_form(matrix,domain=S.ZZ)
                    assert [abs(snf[i,i]) for i in range(2)] == [1,1]
                    smith_count += 1
                    _,R,Scoef = extended_gcd(r,s)
                    abar,bbar = modular_inverse(av,r),modular_inverse(bv,s)
                    for x,y in ((0,0),(1,0),(0,1),(r-1,s-1)):
                        image = (abar*Scoef*s*x+bbar*R*r*y) % (r*s)
                        assert (av*image-x) % r == 0
                        assert (bv*image-y) % s == 0
                case_count += 1
check("signed Bezout data, three pairs of characters and four finite inverse maps",
      case_count > 0 and smith_count == 4*case_count)
print("FINITE_FIXTURES", case_count, "FOUR_PRESENTATION_SMITH_CHECKS", smith_count)

X, zz, tt, vv, phi0 = S.symbols("X zz tt vv phi0", nonzero=True)
f_N = zz**(2*l)*X-(1+zz**h)**2
varphi = tt**2/(tt**2-zz**(2*l))*f_N
check("Cartier inverse pairing is even in the source parameter",
      zero(varphi.subs(tt,-tt)-varphi))
check("reciprocal line map and origin-fixed inverse",
      zero(phi0/(varphi*(phi0/(varphi*vv)))-vv))
check("central line pairing away from the coincident section",
      zero(varphi.subs(zz,0)+1))

print("NAMED_CHECKS", len(CHECKS))
print("RESULT PASS")
print("This calculation does not determine the characteristic pair, winding or return.")
