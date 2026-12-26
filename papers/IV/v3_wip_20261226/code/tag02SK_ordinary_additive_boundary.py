"""Integral source and boundary cones at the three type III and IV cap sites.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as S
from integer_chain import cone, hom, ints

root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)
source = root / 'primitive_source_translation.json'
data = {x['row']: x for x in json.loads(source.read_text(encoding='utf-8'))['cases']}
outputs = []
for row, p, block, kind in [(47, 2, 1, 'III'), (56, 2, 2, 'III'),
                            (56, 3, 1, 'IV')]:
    a = data[row]
    gram = S.Matrix(a['gram'])
    T0 = S.Matrix(a['actual_suspension_translation'])
    eye = S.eye(10)
    F = eye[:, 1]
    ri = [i for i, name in enumerate(a['basis'])
          if name.startswith(f'I{p}_{block}_C')]
    roots = eye[:, ri]
    L = S.Matrix.hstack(F-sum((roots[:, j] for j in range(p-1)),
                             S.zeros(10, 1)), roots)
    Lleft = (L.T*L).inv()*L.T
    for b in [1, p]:
        T = T0**b
        Pc = Lleft*T*L
        assert L*Pc == T*L
        assert Pc.T*Pc == S.eye(p)
        pdims = {0: 1, 1: p, 2: 10, 3: 1, 4: 1}
        pd = {1: S.zeros(1, p), 2: L.T*gram, 3: S.zeros(10, 1),
              4: S.ones(1, 1), 5: S.zeros(1, 0)}
        pf = {0: S.eye(1), 1: Pc.inv().T, 2: T,
              3: S.eye(1), 4: S.eye(1)}
        wd, wdims = cone(pd, pf, pdims)
        WH = {j: hom(wd[j], wd[j+1]) for j in range(1, 5)}
        ndims = {0: 1, 1: p, 2: p, 3: 1}
        nd = {1: S.zeros(1, p), 2: L.T*gram*L,
              3: S.zeros(p, 1), 4: S.zeros(1, 0)}
        nf = {0: S.eye(1), 1: Pc.inv().T, 2: Pc, 3: S.eye(1)}
        ed, edims = cone(nd, nf, ndims)
        EH = {j: hom(ed[j], ed[j+1]) for j in range(1, 5)}
        inc = {0: S.eye(1), 1: S.eye(p), 2: L,
               3: S.eye(1), 4: S.zeros(1, 0)}
        iw = {j: S.diag(inc.get(j, S.zeros(pdims.get(j, 0), ndims.get(j, 0))),
                        inc.get(j-1, S.zeros(pdims.get(j-1, 0), ndims.get(j-1, 0))))
              for j in range(1, 5)}
        for j in range(2, 5):
            assert wd[j]*iw[j] == iw[j-1]*ed[j]
        maps = {j: WH[j][2]*iw[j]*EH[j][1] for j in range(1, 5)}
        fibre = EH[2][2]*S.ones(p, 1).col_join(S.zeros(p, 1))
        Lcycle = EH[3][2]*S.Matrix([1]+[0]*p)
        # A source fibre traced in the actual suspension direction.
        Fgamma = EH[3][2]*S.Matrix([0]+[1]*p)
        record = dict(row=row, kind=kind, b=b, line_multiple=a['denominator']//b,
                      source_gram=ints(gram), component_columns=ints(L),
                      translation=ints(T), component_permutation=ints(Pc),
                      source_differentials={str(j): ints(x) for j, x in pd.items()},
                      boundary_differentials={str(j): ints(x) for j, x in nd.items()},
                      exterior_cone={str(j): ints(x) for j, x in wd.items()},
                      boundary_cone={str(j): ints(x) for j, x in ed.items()},
                      exterior_homology={str(j): WH[j][0] for j in WH},
                      boundary_homology={str(j): EH[j][0] for j in EH},
                      boundary_representatives={str(j): ints(EH[j][1]) for j in EH},
                      exterior_representatives={str(j): ints(WH[j][1]) for j in WH},
                      boundary_maps={str(j): ints(maps[j]) for j in maps},
                      boundary_F=ints(fibre), exterior_F=ints(maps[2]*fibre),
                      boundary_L=ints(Lcycle), boundary_Fgamma=ints(Fgamma))
        outputs.append(record)
        print(f'OS{row} {kind}: b={b}, a={a["denominator"]//b}')
        print(' H(W)=',record['exterior_homology'],'H(E)=',record['boundary_homology'])
        print(' H2 map=',record['boundary_maps']['2'],'F=',record['boundary_F'])
        print(' H3 map=',record['boundary_maps']['3'],
              'L=',record['boundary_L'],'Fgamma=',record['boundary_Fgamma'])

result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
(result_root / 'ordinary_additive_boundary.json').write_text(json.dumps(dict(
    status='PASS', scope='Full integral source and boundary cone maps; cap maps as in 02SK.',
    cases=outputs), indent=2)+'\n', encoding='utf-8')
print('PASS: all six exact source-boundary chain maps, all homology degrees and marked fibre/source traces.')
