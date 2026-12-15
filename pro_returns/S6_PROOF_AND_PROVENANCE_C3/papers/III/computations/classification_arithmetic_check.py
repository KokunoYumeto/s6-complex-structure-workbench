#!/usr/bin/env python3
"""Bounded exact arithmetic for the actual Paper III classification tables.

Program by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026.

This program reads the actual Q110 table, checks its integral matrices and
cocycles, and independently enumerates the stated natural/vertical section
pairs. It also differentiates the four displayed deformation constraints.
It does not certify geometric realization, source foundations, analytic root
continuations, any large cochain table, or the complete classification proof.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from datetime import datetime, timezone
from functools import reduce
from pathlib import Path

import sympy as sp

import argparse

_parser = argparse.ArgumentParser(description=__doc__)
_parser.add_argument("--paper", type=Path, default=Path(__file__).resolve().parent.parent / "paper.tex")
_parser.add_argument("--receipt", type=Path, help="Optional path for the full check receipt; no file is written by default.")
_args = _parser.parse_args()

def _save_receipt(value):
    if _args.receipt is not None:
        _args.receipt.write_text(json.dumps(value, indent=2) + "\n")

HERE = Path(__file__).resolve().parent
PAPER = _args.paper
TEXT = PAPER.read_text()
CHECKS = []


def check(name, condition, data=None):
    CHECKS.append({"name": name, "pass": bool(condition), "data": data})


def fragment(start, end):
    a = TEXT.index(start)
    return TEXT[a:TEXT.index(end, a)]


J = sp.Matrix([[0, 1], [-1, 0]])
HEIGHT_DENOMINATORS = {43: 2, 45: 8, 46: 4, 47: 14, 49: 6, 50: 12, 55: 20, 56: 30}
profile_text = fragment("\\begin{definition}[Ordered elliptic profile data]",
                        "\\begin{proposition}[Degree-one whole-fibre linearizations]")
pattern = re.compile(
    r"^\s*(43|45|46|47|49|50|55|56)&\\mathrm\{(base|II|III|IV)\}&(\d+)&([^&]+)"
    r"&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)\\\\", re.M)
profiles = {}
for m in pattern.finditer(profile_text):
    osid, profile, order, kind = int(m[1]), m[2], int(m[3]), m[4]
    numbers = list(map(int, m.groups()[4:]))
    A = sp.Matrix(2, 2, numbers[:4])
    g = sp.Matrix(numbers[4:])
    profiles.setdefault((osid, profile), []).append((order, kind, A, g))
check("Q110:21 parsed profiles", len(profiles) == 21, len(profiles))


def multiplicative_order(kind):
    m = re.fullmatch(r"I_\{(\d+)\}", kind)
    return int(m[1]) if m else None


def local_data(A, g, kind):
    B = A - sp.eye(2)
    n = multiplicative_order(kind)
    if n is not None:
        nz = next(B[:, i] for i in range(2) if B[:, i] != sp.zeros(2, 1))
        content = math.gcd(*map(int, nz))
        u = nz / content
        first = next(int(x) for x in u if x)
        if first < 0:
            u = -u
        k = next(sp.Rational(g[i], u[i]) for i in range(2) if u[i])
        check("primitive transvection", B == n * u * u.T * J and g == k * u)
        # Bezout gives r with det(u,r)=1, and B*r=n*u.
        r1, r2 = map(int, sp.gcdex(int(u[0]), int(u[1]))[:2])
        r = sp.Matrix([-r2, r1])
        x = sp.Rational(k, n) * r
        return n // math.gcd(n, int(k)), int(k), x
    x = B.inv() * g
    order = sp.ilcm(*[int(sp.denom(v)) for v in x])
    return int(order), None, x


enumeration = []
all_pairs = accepted_pairs = all_markers = natural_count = vertical_count = 0
for key, entries in sorted(profiles.items()):
    entries.sort()
    osid, profile = key
    d = HEIGHT_DENOMINATORS[osid]
    check(f"{key}: consecutive peripheral order", [x[0] for x in entries] == list(range(1, len(entries) + 1)))
    product = sp.eye(2)
    cocycle = sp.zeros(2, 1)
    local = []
    for order, kind, A, g in entries:
        check(f"{key}/{order}:SL2", A.det() == 1)
        cocycle += product * g
        product = product * A
        local.append(local_data(A, g, kind))
    check(f"{key}:product", product == sp.eye(2))
    check(f"{key}:closed cocycle", cocycle == sp.zeros(2, 1))
    full_product = sp.eye(4)
    for (_, kind, A, g), (_, _, x) in zip(entries, local):
        beta = -g.T * J * A
        T = sp.eye(4)
        T[:2, :2] = A
        T[:2, 3] = g
        T[2, :2] = beta
        T[2, 3] = (beta * x)[0]
        full_product = full_product * T
    expected = sp.eye(4)
    expected[2, 3] = -sp.Rational(1, d)
    check(f"{key}:full rational height winding", full_product == expected, str(full_product[2, 3]))
    divisors = sp.divisors(d)
    accepted = [(a, d // a) for a in divisors if all(a % o == 0 or (d // a) % o == 0 for o, _, _ in local)]
    markers = [(i, multiplicative_order(kind)) for i, (_, kind, _, _) in enumerate(entries) if multiplicative_order(kind) is not None]
    all_pairs += len(divisors)
    accepted_pairs += len(accepted)
    all_markers += len(accepted) * (len(markers) + 1)
    natural, vertical = [], []
    for selected, n in markers:
        if d % n:
            continue
        for a in sp.divisors(d // n):
            b = d // (n * a)
            vertical.append((selected + 1, n, a, b))
            k = local[selected][1]
            selected_ok = n == 1 or ((a * k - b * k) % n == 0 and a * k % n in {1 % n, -1 % n})
            elsewhere_ok = all(a % o == 0 or b % o == 0 for i, (o, _, _) in enumerate(local) if i != selected)
            if selected_ok and elsewhere_ok:
                natural.append((selected + 1, n, a, b))
    natural_count += len(natural)
    vertical_count += len(vertical)
    enumeration.append({"profile": f"{osid}/{profile}", "natural": len(natural), "vertical": len(vertical),
                        "natural_rows": natural, "vertical_rows": vertical})
check("02KT:104 factor pairs", all_pairs == 104, all_pairs)
check("02KT:88 accepted pairs", accepted_pairs == 88, accepted_pairs)
check("02KT:348 marked initial data", all_markers == 348, all_markers)
check("02KX:172 natural initial data", natural_count == 172, natural_count)
check("02KX:226 vertical initial data", vertical_count == 226, vertical_count)

# Independent differentiation of the twelve actual coefficient constraints.
t = sp.Symbol("t")
models = [
    (12*t*(t**3-6*t**2+15*t-12), 4*t*(2*t**5-18*t**4+72*t**3-144*t**2+135*t-27)),
    (12*t*(9*t**3+36*t**2+42*t+14), 12*t*(18*t**5+108*t**4+234*t**3+222*t**2+87*t+8)),
    (3*(8*t-1)*(8*t**3+87*t**2+96*t-64), (8*t-1)*(64*t**5+1040*t**4+3925*t**3+100*t**2+3200*t-512)),
    (75*(5*t-1)*(5*t**3+45*t**2+39*t-25), 25*(5*t-1)**2*(25*t**4+340*t**3+1086*t**2+100*t+625)),
]
deformations = [
    (45,8,0,0,0,-2**30*3**27,-11664*t**2*(3*t**2-14*t+27)),
    (47,7,sp.Rational(-8,9),2,0,2**50*3**31*7**5,-432*t**2*(4*t+9)*(9*t+8)**2),
    (55,5,0,4,sp.Rational(1,8),-2**66*3**48,-114791256*t**4*(t+10)*(8*t-1)**2),
    (56,5,0,3,sp.Rational(1,5),-2**27*3**28*5**41,-7464960000*t**3*(3*t+25)*(5*t-1)**3),
]
for (F,H),(osid,N,b,B,a,expected_det,expected_delta) in zip(models,deformations):
    delta = sp.expand(F**3-27*H**2)
    check(f"02KN/OS{osid}:discriminant", sp.expand(delta-expected_delta)==0)
    columns = [sp.expand(3*F**2*t**i) for i in range(5)] + [sp.expand(-54*H*t**i) for i in range(7)]
    rows = [[p.coeff(t,j) for p in columns] for j in range(13-N,13)]
    rows += [[sp.diff(p,t,j).subs(t,b) for p in columns] for j in range(B)]
    rows += [[a**i for i in range(5)]+[0]*7, [0]*5+[a**i for i in range(7)]]
    if osid == 56:
        rows.append([0]*5+[0]+[i*a**(i-1) for i in range(1,7)])
    rows.append([0,0,0,0,1]+[0]*7)
    if osid == 45:
        rows.append([0,0,0,1,0]+[0]*7)
    mat = sp.Matrix(rows)
    check(f"02KN/OS{osid}:twelve constraints", mat.shape==(12,12))
    actual_det = mat.det(method="domain-ge")
    check(f"02KN/OS{osid}:Jacobian determinant", actual_det==expected_det, str(actual_det))

receipt = {
    "run": "S6_PROOF_AND_PROVENANCE_C2", "agent": "GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2",
    "credit": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "paper": str(PAPER), "paper_sha256": hashlib.sha256(PAPER.read_bytes()).hexdigest(),
    "profile_fragment_sha256": hashlib.sha256(profile_text.encode()).hexdigest(),
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "passed": sum(r["pass"] for r in CHECKS), "total": len(CHECKS),
    "scope": __doc__, "checks": CHECKS, "enumeration": enumeration,
}
out = _args.receipt
_save_receipt(receipt)
print(json.dumps({"passed": receipt["passed"], "total": receipt["total"], "receipt": (str(out) if out else None)}))
if receipt["passed"] != receipt["total"]:
    print(json.dumps([r for r in CHECKS if not r["pass"]], indent=2))
    raise SystemExit(1)
