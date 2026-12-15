# Independent central-fibre calculation

Implementation: GPT-6 Astra (OpenAI), ChatGPT Pro mode; author `/root`; run `S6_PROOF_AND_PROVENANCE_C2`. Portable output interface and replay: `/root/later_state`, same model/run.

From the Paper V directory, run:

```bash
python computations/central_E2_complement_basis.py --output central_E2.json
```

Python 3 and SymPy are required; the tested SymPy version is pinned in `requirements.txt`. The program is independent of the working directory and reads no input file. A replay from `/tmp` passed all 144 assertions; its complete result is included as `central_E2_complement_basis.json`.

The input is the explicitly constructed three-dimensional unit-cube Kuhn triangulation with its periodic face identifications. The code constructs coordinate-complement quotient bases, all signed exterior incidence maps, differential squares and ambient incoming Smith factors. It gives the integral \(E_2\) table for Paper V 02QK with no torsion. After the separately proved geometric collapse, the central Betti numbers are \((1,3,9,9,10,3,1)\). These differ from the specialization-image ranks \((1,3,9,9,9,3,1)\).

The author read the earlier supplied program before writing this implementation. No producer helper, saved matrix, or saved answer is imported. This disclosure and the exact method are also in the JSON output. The code does not prove the geometric identification of the complex, the logarithmic collapse comparison, or the vanishing of the remaining higher differential; those are separate written proofs. Only the CLI and output-path handling differ from the original C2 independent checker, whose before/after hashes and exact diff are in the review records.
