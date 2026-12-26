"""The selected I3 atlas, characteristic sums, fan representatives and witnesses.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from fractions import Fraction
import gc
import json
import runpy

def assemble(replay):
    def read(relative):
        return json.loads((replay / ('results/selected_i3/' + Path(relative).name + '.json')).read_bytes())
    curves = read('e6_selected_i3_fixed_curve_normals')
    surfaces = read('e6_selected_i3_fixed_surfaces')
    lower = read('e6_selected_i3_lower_relative')
    moving = read('e6_selected_i3_moving_c2')
    curve_pair = list(map(Fraction, curves['sum_physical_M_inner_pair']))
    surface_pair = list(map(Fraction, surfaces['surface_physical_M_pair']))
    corner_pairs = [list(map(Fraction, surfaces['interior_corner_ledger'][end]['physical_M_pair']))
                    for end in ('zero', 'infinity')]
    compact = [sum(x) for x in zip(curve_pair, surface_pair, *corner_pairs)]
    assert compact == [-63, 453]
    low = list(map(Fraction, lower['four_surface_physical_M_inner_pair']))
    assert low == [72, -348]
    move = list(map(Fraction, moving['moving_reference_pair']))
    assert moving['collision_c2'] == -19 and moving['reference_c2'] == 0
    assert moving['collision_c1_square'] == -75 and move == [-56, -101]
    inner = [sum(x) for x in zip(compact, low, move)]
    assert inner == [-47, 4] == moving['complete_inner_pair']
    physical = [-x for x in inner]
    assert physical == [47, -4] == moving['complete_jin_pair']
    k, ell = physical
    native = [ell / 4, k - ell / 4]
    mu, nu = native
    assert native == [-1, 48] == moving['fixed_C0_pair']
    assert [mu + nu, 4 * mu] == physical
    assert (4 * k - ell) / 24 == 8 == moving['index']
    fans = read('e6_selected_i3_all_fans')
    peer = read('e6_selected_i3_all28_peer')
    assert fans['entry_bound'] == 18 and fans['unimodular_inputs'] == 6504
    assert fans['canonical_fans'] == 814 and len(fans['all28_witnesses']) == 28
    print('EXACT FRACTION ASSEMBLY', json.dumps({
        'compact_pair': list(map(str, compact)), 'lower_pair': list(map(str, low)),
        'moving_minus_reference_pair': list(map(str, move)), 'inner_pair': list(map(str, inner)),
        'physical_pair': list(map(str, physical)), 'native_pair': list(map(str, native)),
        'source_index': 8, 'all_fan_checks': fans['checks'], 'all28_peer_status': peer['status']}))
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    base=Path(__file__).resolve().parents[1]
    (base/'results'/'selected_i3').mkdir(parents=True,exist_ok=True)
    for name in ['e6_selected_i3_infinity_fan.py', 'e6_selected_i3_common_fan.py', 'e6_selected_i3_corner_lifts.py', 'e6_selected_i3_p_one_cayley.py', 'e6_selected_i3_generic_corner_index.py', 'e6_selected_i3_fixed_faces.py', 'e6_selected_i3_fixed_curve_normals.py', 'e6_selected_i3_fixed_surfaces.py', 'e6_selected_i3_p_one_lower.py', 'e6_selected_i3_lower_relative.py', 'e6_selected_i3_moving_star.py', 'e6_selected_i3_moving_cap.py', 'e6_selected_i3_moving_c2.py', 'e6_selected_i3_outer_transfer.py', 'e6_selected_i3_first_flop.py', 'e6_selected_i3_vertical_integer.py', 'e6_selected_i3_vertical_fans.py', 'e6_selected_i3_all_fans.py', 'e6_selected_i3_all28_peer.py']:
        print(name,flush=True)
        runpy.run_path(str(base/'code'/'selected_i3'/name),run_name='__main__')
        gc.collect()
    assemble(base)
