"""Convert the source catalogue and root orders to the cap notation in 02UJ.

Implementation by GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
The source table and the order calculations are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.
"""
from pathlib import Path
import json
import sympy as S

input_path = Path(__file__).resolve().parents[1] / 'results' / 'tag02SW_orders.json'


def catalogue():
    data = json.loads(input_path.read_text(encoding="utf-8"))
    rows = []
    l,k = S.symbols('l k', integer=True)
    for i,branch in enumerate(data['branches'],1):
        assert branch['id']==f'02SW-{i:02}'
        # In row 23 only the second slot varies. In the winding table l
        # denotes its free index, called k in the two-slot parametrization.
        second = l if i==23 else k
        def expression(field):
            total = S.Integer(0)
            for term in branch[field]:
                x,y = term['powers']
                total += S.Rational(term['coefficient'])*l**x*second**y
            return S.expand(total)
        def fibre(name):
            return name.replace('_','').replace('^','')
        def cap(slot):
            t = branch[slot]
            source,root = fibre(t['source']),fibre(t['root'])
            kind = {'good':'good','regular':'absent','reduced':'reduced '+root,
                    'quadratic':'semistable I2'}[t['kind']]
            if kind=='absent': source=None
            m = expression('m_infty' if slot=='left' else 'm_0')
            assert m == t['offset']+t['step']*(l if slot=='left' else second)
            return dict(source_fibre=source,kind=kind,root_fibre=root,m=str(m))
        a,b = branch['a'],branch['b']
        M = expression('M')
        assert S.expand(M-expression('m_infty')*expression('m_0'))==0
        H,chi=expression('H'),expression('chi')
        assert S.expand(expression('A')-(H/2-chi))==0
        assert branch['empty']==(i==4)
        rows.append(dict(id=f'CS{i:02}',os=branch['os'],profile=fibre(branch['profile']),
                         a=a,b=b,cap_infty=cap('left'),cap_0=cap('right'),
                         m_infty=str(expression('m_infty')),m_0=str(expression('m_0')),
                         M=str(M),M_over_b=str(S.expand(M/b)),H=str(H),chi=str(chi),
                         empty=branch['empty']))
    assert len(rows)==31
    return rows
