"""The two parameter conventions, dual lines and reflected characteristic pair.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as S

ROOT = Path(__file__).resolve().parents[1] / 'results'
ROOT.mkdir(exist_ok=True)
checks = []


def check(name, expression):
    if isinstance(expression, (list, tuple, S.MatrixBase)):
        passed = all(S.simplify(x) == 0 for x in expression)
    elif isinstance(expression, bool):
        passed = bool(expression)
    else:
        passed = S.simplify(expression) == 0
    assert passed, name
    checks.append({"name": name, "pass": True})


z, c0, c1, alpha, kappa = S.symbols("z c0 c1 alpha kappa", nonzero=True)
q = z*c0*c1
Z_half, V_half = kappa*q/z, c1
Z_target, V_target = Z_half/(kappa*q), V_half/alpha
check("actual_source_period_cancels_kappa", Z_target-1/z)
check("target_line_unit_retained", V_target-c1/alpha)
d0, d1 = q/V_target, V_target/Z_target
check("reflected_first_normal_coordinate", d0-alpha*z*c0)
check("reflected_second_normal_coordinate", d1-z*c1/alpha)
check("physical_height_preserved", Z_target*d0*d1-q)
check("second_chart_tangent", 1/Z_target-z)
check("second_chart_first_normal", Z_target*d0-alpha*c0)
check("second_chart_second_normal", Z_target*d1-c1/alpha)

a0, a1, b0, b1, tau = S.symbols("a0 a1 b0 b1 tau", nonzero=True)
check("homogeneous_source_coordinate_swap", a0/a1-1/(a1/a0))
check("homogeneous_first_normal_matches", a1*tau*b0-tau*(a1/a0)*(a0*b0))
check("homogeneous_second_normal_matches", a1*b1/tau-(a1/a0)*(a0*b1)/tau)


def qm(p, v):
    w, x, y, zq = p
    a, b, c, d = v
    return S.Matrix([w*a-x*b-y*c-zq*d,
                     w*b+x*a+y*d-zq*c,
                     w*c-x*d+y*a+zq*b,
                     w*d+x*c-y*b+zq*a])


def qc(p):
    return S.Matrix([p[0], -p[1], -p[2], -p[3]])


i = S.Matrix([0, 1, 0, 0])
j = S.Matrix([0, 0, 1, 0])
r, d = qm(j, i), -i
ur, ui, vr, vi = S.symbols("ur ui vr vi", real=True)
u = S.Matrix([ur, ui, vr, -vi])  # u=a0+j*a1, with right complex coefficients.
check("literal_Cox_source_swap_rud", qm(qm(r, u), d)-S.Matrix([vr, vi, ur, -ui]))
check("r_is_unit", qm(r, qc(r))-S.Matrix([1, 0, 0, 0]))
check("d_is_unit", qm(d, qc(d))-S.Matrix([1, 0, 0, 0]))

br, bi, cr, ci, tr, ti = S.symbols("br bi cr ci tr ti", real=True)
v = S.Matrix([br, bi, cr, ci])  # v=b0+j*conj(b1).
tq = S.Matrix([tr, ti, 0, 0])
# b0 -> tau*b0, b1 -> conjugate(tau)*b1, where |tau|=1.
v_target = S.Matrix([tr*br-ti*bi, tr*bi+ti*br,
                     tr*cr+ti*ci, tr*ci-ti*cr])
check("opposite_normal_gauge_is_physical_right_scalar", qm(v, tq)-v_target)
norm_u = sum(x*x for x in u)
h = qm(qm(u, i), qc(u))/norm_u
Q = qm(u, v)
check("unit_h_square_minus_one", qm(h, h)+S.Matrix([1, 0, 0, 0]))
check("boundary_middle_exponential_identity", qm(-h, Q)-qm(qm(u, d), v))
check("full_Cox_product_arrow", qm(qm(qm(r, -h), Q), tq)-qm(qm(qm(r, u), d), v_target))

sr, si = S.symbols("sr si", real=True)
physical = S.Matrix([sr, si, 0, 0])
check("physical_circle_commutes_with_tau", qm(tq, physical)-qm(physical, tq))
check("physical_equivariance_of_full_arrow",
      qm(qm(qm(qm(r, -h), Q), physical), tq)
      - qm(qm(qm(qm(r, -h), Q), tq), physical))

y1, y2, y3, e0, e1 = S.symbols("y1 y2 y3 e0 e1", real=True)
y = S.Matrix([0, y1, y2, y3])
ey = S.Matrix([e0, e1*y1, e1*y2, e1*y3])
norm_e = e0**2+e1**2*(y1**2+y2**2+y3**2)
check("cap_exponential_inverse_scalar", qm(ey, qc(ey))-S.Matrix([norm_e, 0, 0, 0]))
check("cap_base_rotation_inverse", qm(qm(qc(r), qm(qm(r, y), qc(r))), r)-y)
# With e0=cos(pi|y|/2), e1=-sin(pi|y|/2)/|y|, norm_e=1,
# and ey is the smooth exponential at y=0. Its explicit inverse is qc(ey).
check("cap_fibre_inverse_before_unit_relations",
      qm(qm(qm(qc(ey), qc(r)), qm(qm(qm(r, ey), Q), tq)), qc(tq))
      - norm_e*(tr**2+ti**2)*Q)

k, ell = S.Integer(6), S.Integer(0)
# The meridian pair on the Jin completion is (k,ell).
# Parameter reversal, or dualizing on this same completion, changes both signs.
U_on_P = S.Matrix([-k, -ell])
M_on_N = -S.Matrix([k,ell])
check("meridian_on_positive_parameter_completion", U_on_P-S.Matrix([-6, 0]))
check("meridian_on_Jin_completion", -U_on_P-S.Matrix([k, ell]))
check("physical_on_Jin_completion", M_on_N-U_on_P)
A_U = (4*k-ell)/24
A_M = (4*M_on_N[0]-M_on_N[1])/24
check("meridian_index", A_U-1)
check("physical_index", A_M+A_U)
m, n = M_on_N[0]-6*A_M, 6*A_M
check("fixed_edge_relative_m",m)
check("fixed_edge_relative_n",n+6)
report = {
    "status": "PASS", "checks_count": len(checks), "checks": checks,
    "statement": "01UK",
    "chart_arrow": "(z,c0,c1)->(1/z,alpha*z*c0,alpha^-1*z*c1)",
    "cap_arrow": "(y,qH,rho)->(r*y*r^-1,r*exp(-pi*y/2)*qH*tau(rho),-rho), r=j*i",
    "meridian_pair_P": list(map(int,U_on_P)),
    "meridian_pair_N": [int(k),int(ell)],
    "physical_pair_N": list(map(int,M_on_N)),
    "A_U": int(A_U), "A_M": int(A_M),
    "completion_dictionary": "P_T=M_(f_T^-1); N_T=M_fT is the parameter reversal carrying x unchanged",
    "relative_fixed_edge_coordinates": [int(m),int(n),int(A_M)],
    "not_assigned": ["C2 relative integers", "arbitrary-fan return formula"],
}
(ROOT/"source_cusp_reflected_pair.json").write_text(json.dumps(report, indent=2)+"\n", encoding='utf-8')
print(f"PASS {len(checks)} exact reflected-chart, actual-cap and characteristic identities.")
