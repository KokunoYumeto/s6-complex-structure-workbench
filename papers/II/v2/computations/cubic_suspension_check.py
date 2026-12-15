#!/usr/bin/env python3
"""Bounded exact check of the actual 01CI table, not a classification proof.

Written in S6_PROOF_AND_PROVENANCE_C2 by /root/i_arithmetic_edit,
GPT-6 Astra (OpenAI), ChatGPT Pro mode, 13 December 2026.
No earlier check program or output is imported.
"""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import re
import sympy as sp

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--receipt", type=Path, help="optional path for a JSON calculation receipt")
args = parser.parse_args()
paper = Path(__file__).resolve().parents[1] / "paper.tex"
text = paper.read_text()
start = text.index(r"\begin{cited}[Cubic suspensions")
end = text.index(r"\end{proof}", start) + len(r"\end{proof}")
passage = text[start:end]
table = passage.split(r"\text{plane type}", 1)[1].split(r"\end{array}", 1)[0]
printed = []
for line in table.splitlines():
    if "&" not in line or "link" in line:
        continue
    fields = line.strip().rstrip("\\").split("&")
    if len(fields) == 3 and fields[1].strip().isdigit():
        printed.append((fields[0].strip(), int(fields[1]), int(fields[2])))
assert len(printed) == 6, printed
groups = [
    [f"A{n}" for n in range(1, 5)], ["A5"],
    [f"A{n}" for n in range(6, 11)], ["D4"],
    [f"D{n}" for n in range(5, 10)], ["E6", "E7", "E8"],
]
expected = {name: (pg, link) for names, (_, pg, link) in zip(groups, printed)
            for name in names}
x, y = sp.symbols("x y")
cases = []
for n in range(1, 11):
    cases.append((f"A{n}", x**2 + y**(n+1), Q(1, 2), Q(1, n+1),
                  n, (n+1)//2))
for n in range(4, 10):
    cases.append((f"D{n}", x**2*y + y**(n-1), Q(n-2, 2*(n-1)),
                  Q(1, n-1), n, n//2 + 1))
cases.extend([
    ("E6", x**3+y**4, Q(1, 3), Q(1, 4), 6, 3),
    ("E7", x**3+x*y**3, Q(1, 3), Q(2, 9), 7, 4),
    ("E8", x**3+y**5, Q(1, 3), Q(1, 5), 8, 4),
])
rows = []
for name, polynomial, wx, wy, mu, delta in cases:
    assert all(i*wx+j*wy == 1
               for (i, j), _ in sp.Poly(polynomial, x, y).terms())
    gb = sp.groebner([sp.diff(polynomial, x), sp.diff(polynomial, y)],
                     x, y, order="lex", domain=sp.QQ)
    leads = [p.LM(order=gb.order).exponents for p in gb.polys]
    basis = [(i, j) for i in range(mu+1) for j in range(mu+1)
             if not any(i >= a and j >= b for a, b in leads)]
    assert len(basis) == mu, (name, basis, leads)
    # Positive exponent points on or below the weighted Newton plane.
    pg_points = [(i, j, k)
                 for i in range(1, int(1/wx)+1)
                 for j in range(1, int(1/wy)+1)
                 for k in range(1, 4)
                 if i*wx + j*wy + Q(k, 3) <= 1]
    # Direct three-variable Jacobian calculation, with z-exponent 0 or 1.
    radical = [(i, j, k) for i, j in basis for k in (0, 1)
               if ((i+1)*wx + (j+1)*wy + Q(k+1, 3)).denominator == 1]
    result = (len(pg_points), len(radical))
    assert result == expected[name], (name, result, expected[name])
    assert result == (0, 0) or delta >= 3
    rows.append({"type": name, "mu": mu, "delta": delta,
                 "weights": [str(wx), str(wy), "1/3"],
                 "jacobian_basis": basis, "pg_points": pg_points,
                 "radical_monomials": radical, "pg": result[0],
                 "link_b1": result[1]})
max_pg = [0]*6
max_link = [0]*6
for budget in range(1, 6):
    max_pg[budget] = max([max_pg[budget-1]] +
                        [row["pg"] + max_pg[budget-row["delta"]]
                         for row in rows if row["delta"] <= budget])
    max_link[budget] = max([max_link[budget-1]] +
                          [row["link_b1"] + max_link[budget-row["delta"]]
                           for row in rows if row["delta"] <= budget])
assert (max_pg[5], max_link[5]) == (1, 2)
receipt = {
    "run": "S6_PROOF_AND_PROVENANCE_C2",
    "agent": "/root/i_arithmetic_edit",
    "credit": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
    "result": "PASS",
    "receiving_passage_sha256": hashlib.sha256(passage.encode()).hexdigest(),
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "sympy_version": sp.__version__,
    "scope": "19 normal forms: exact Jacobian dimensions, weighted Newton counts, "
             "direct surface radical counts, actual printed table, all collections "
             "of these types of total delta at most five",
    "limits": "Does not prove Arnold exhaustiveness, Newton adjunction, Steenbrink "
              "intersection theorem, Milnor topology, or the full geometric argument.",
    "printed_rows": printed,
    "max_pg_by_delta_budget": max_pg,
    "max_link_b1_by_delta_budget": max_link,
    "rows": rows,
}
if args.receipt is not None:
    args.receipt.write_text(json.dumps(receipt, indent=2) + "\n")
print("PASS: 19 types; exact table and total-delta bounds match.")
