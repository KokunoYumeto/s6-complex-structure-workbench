# Supplementary exact computations for Paper II

Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode.

Python3 and SymPy are required. The recorded executions used SymPy1.14. Run from any directory:

```bash
python papers/II/computations/four_point_periods.py
python papers/II/computations/cotangent_examples.py
python papers/II/computations/monodromy_tables.py
python papers/II/computations/cubic_suspension_check.py
```

The first three programs write a JSON result beside themselves. The first checks the four-point matrices and symbolic covariance formulas; it does not prove analytic gluing. The second checks the finite algebra in the specified cotangent examples; imported analytic theorems remain separate. The third reads the actual LaTeX tables in the adjacent paper.tex and verifies their finite integer and rational arithmetic. Its bounded cyclotomic samples do not prove an unbounded recurrence; the corresponding argument is printed in the paper.

The fourth program reads the actual cubic-suspension table in the adjacent paper.tex. It constructs the plane Jacobian bases by exact Gröbner calculation, counts the positive Newton points and the integral shifted weights of the surface Jacobian algebra, and checks all nineteen normal forms and all collections with total delta at most five. It prints its result; the optional argument --receipt PATH writes a detailed JSON receipt to the chosen path. It does not prove Arnold's classification, Newton adjunction, Steenbrink's intersection theorem or the topology of Milnor fibres. All four distinguish a successful calculation from the geometric result it supports.
