#!/usr/bin/env python3
"""Replay K106 from the attached repository locator at the pinned commit.

Default: verify the existing run at --work-root.  --run creates that run from
the pinned, hash-checked original inputs.  --package saves the actual programs,
outputs and stdout streams under prefixed names.  All record transformations
are printed as exact old/new field maps, with both byte inverses checked.
This reuses the original mathematical algorithms and earns no independent
proof credit.  The caller records the check in CHECK_EVENTS.tsv.
"""
from __future__ import annotations

import argparse
import copy
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import urllib.request

COMMIT = 'a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'
REPOSITORY = 'KokunoYumeto/s6-complex-structure-workbench'
REPOSITORY_ROOT = 'pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/S6_10_PAPERS/code/IV/replay_cp29_k106/'
# (exact relative path, Git blob SHA1, byte length).  These constants are the
# original directory entries at COMMIT; they are retrieval inputs, not a
# newly assigned mathematical certificate.
FILES = (
    ('code/part3/e6_selected_i3_all_fans.json', '0a08fb2011849ba8f8e1e226acc02a696f293d24', 770793),
    ('code/part3/e6_selected_i3_all_fans.py', 'bc1e2143bd0a07896bbdc6283c1f387ace57f84e', 12457),
    ('code/part3/e6_selected_i3_common_fan.json', '9e75b26ce06fb04cde3881d2e85d140dda1e466a', 9166741),
    ('code/part3/e6_selected_i3_common_fan.py', '2c4986a9482a3223b715f2c32e48326d7b065c8a', 15687),
    ('code/part3/e6_selected_i3_corner_lifts.py', 'a814c68368f7fa8ad0d6aef01e4573761b0f4daa', 14388),
    ('code/part3/e6_selected_i3_first_flop.json', '1829ee2927eb9a516994d9c90744a22102cf5bdb', 34331),
    ('code/part3/e6_selected_i3_first_flop.py', 'e6f774284d0c22d429f4a2c0e35ca2925209547f', 9099),
    ('code/part3/e6_selected_i3_fixed_curve_normals.py', '092e76c0ee8b6c86bc440ac59b92d56c86a6a8d8', 7952),
    ('code/part3/e6_selected_i3_fixed_faces.py', '4cdd7f01ff9774919f7ad8d6109d68738fafb24e', 7144),
    ('code/part3/e6_selected_i3_fixed_surfaces.json', 'bf09a43467fc3171a7a0431b913f6bd3b6f0ddf6', 1870262),
    ('code/part3/e6_selected_i3_fixed_surfaces.py', '5b3e747d189d525c2053f77f31d6f6cac029a1c7', 13164),
    ('code/part3/e6_selected_i3_generic_corner_index.json', '30a0cebdd686fcd64909eb394f9168bedf35480e', 4775190),
    ('code/part3/e6_selected_i3_generic_corner_index.py', '522fe5f918dafc166148df22f0a975090773a5eb', 3015),
    ('code/part3/e6_selected_i3_infinity_fan.json', '15683a5e7addca457b722e14f676e9bf5c0d3281', 58826),
    ('code/part3/e6_selected_i3_infinity_fan.py', 'fccc2a7c2e9262bc32e0c22e8b8959f39337076c', 5954),
    ('code/part3/e6_selected_i3_lower_relative.json', '420faf8879f2f1ea3355e83cb3e229351478d205', 34733),
    ('code/part3/e6_selected_i3_lower_relative.py', 'b50580bd22b42f8773837b40ddc18518b5d5a5e4', 5573),
    ('code/part3/e6_selected_i3_moving_cap.json', '1f719e5e7fb20d6c81d58de35eed231ebb15b049', 7382),
    ('code/part3/e6_selected_i3_moving_cap.py', '649ec6fdb27a8f605db2a7ec8238e88dd545b887', 5676),
    ('code/part3/e6_selected_i3_moving_star.json', 'd4bfeb8ef924e05debe196f956e2f53f41a892de', 70609),
    ('code/part3/e6_selected_i3_moving_star.py', '3fbe17110bae1d026243f6d7b485bf95e6222e47', 5920),
    ('code/part3/e6_selected_i3_outer_transfer.json', '90bcaa3873c4f5ae353cc6b55ffa9d282c9a8225', 6815),
    ('code/part3/e6_selected_i3_outer_transfer.py', '305fd4521a3e10bffe576a4b97d84472bdf4aa0d', 6985),
    ('code/part3/e6_selected_i3_p_one_cayley.py', '2b24d2e8e579565985332cca454aef3c5aea6039', 10914),
    ('code/part3/e6_selected_i3_p_one_lower.json', '5bc40feb81ade2ae53526090f536e7f407420de6', 142231),
    ('code/part3/e6_selected_i3_p_one_lower.py', '9671a38e8ae7855b8af7f68a0db25f967f2b9a82', 7101),
    ('code/part3/e6_selected_i3_vertical_fans.json', 'a42eb187e0c22a7c2defb6327776815d1a71e8ce', 85055),
    ('code/part3/e6_selected_i3_vertical_fans.py', '9a9b54f9dd6cfc21ca6bd90d05707f679a79c56a', 6366),
    ('code/part3/integer_chain.py', 'dd4f731dec755bdda4ac2332fe40316c8e2007fc', 1594),
    ('code/part3/source_zero_regular_fan.py', '6dc4e7766dafa8d641a7931b08c61f40b4b9fd52', 19400),
    ('code/part3_root/e6_selected_i3_all28_peer.json', 'ce74499666acbb9a3fb68b01f0f16584aed03daf', 137382),
    ('code/part3_root/e6_selected_i3_all28_peer.py', '719a2d0fc2a2107e164585140aaf34360d17b22c', 6635),
    ('code/part3_root/e6_selected_i3_moving_c2.json', '81a836a1ede9c1173337677d5ae4f770f2a291bb', 58578),
    ('code/part3_root/e6_selected_i3_moving_c2.py', '96f82546ba41a9ae694a59d6b79b242cd8ad9a8f', 7846),
    ('code/part3_root/e6_selected_i3_vertical_integer.json', 'cc1a23ba9809e0d06eb0821c598ab36d811a74d3', 52054),
    ('code/part3_root/e6_selected_i3_vertical_integer.py', '471f91d6fccb3fd35a5dbb393038971fe12853cf', 8881),
    ('notes/part3_bottom_row_winding_working.md', '2e91e791c68affc85653b3362fbb0f3ac2671594', 23497),
    ('notes/part3_e6_order_three_source_working.md', '3acd7a0e9b216ac3146c2140d6521ccf91aafeff', 178840),
    ('notes/part3_e6_selected_i3_all_fan_witness_table.md', 'aa9187676c1690e08df49e3e9a0b7ac13643174f', 1501),
    ('notes/part3_e6_selected_i3_all_fan_witness_table.tex', 'c846c321919cd7de2859ee89f720a8d91d6a1fa2', 2555),
    ('notes/part3_e6_selected_i3_all_fans_working.md', 'db1bcc78370532d7f1a6676ae68abed32820feac', 16377),
    ('notes/part3_e6_selected_i3_first_flop_working.md', '1883b045e06b6e87c0d302599ddb61d9c6005f5a', 19357),
    ('notes/part3_e6_selected_i3_fixed_curve_normals_working.md', 'a149a5530670fd6e4f2366db9cc0feb5153cb20c', 7218),
    ('notes/part3_e6_selected_i3_fixed_surfaces_working.md', 'b4b3e3a20e85163fd776b5face49082a528adc2a', 12183),
    ('notes/part3_e6_selected_i3_lower_relative_working.md', '9c159e69a02095448a3bee9e882a1dea14a1e188', 9965),
    ('notes/part3_e6_selected_i3_moving_c2_working.md', 'dd028051e1512485f381598cfed59d7c6d9b032d', 12232),
    ('notes/part3_e6_selected_i3_moving_cap_working.md', '8b4d201f5c6ef53ba01de6f650dbee25cc145efe', 15987),
    ('notes/part3_e6_selected_i3_moving_star_working.md', 'fc776b4b9be6adbebd2c4410eb68e5c11041141d', 10025),
    ('notes/part3_e6_selected_i3_outer_transfer_working.md', '0543d7a705b91bb9e71e10fe45d27102916666f8', 21753),
    ('notes/part3_e6_selected_i3_p_one_cayley_working.md', '76b8777cda8150e876dec6f0d17b48a1f4694061', 7770),
    ('notes/part3_e6_selected_i3_p_one_lower_working.md', '5a79a20268da20367df95d600197b6b1fec811e5', 5954),
    ('notes/part3_e6_selected_i3_vertical_fans_working.md', '2cbe342b357bc177713eef353ac1abbe0aabc8d9', 14033),
    ('notes/part3_e6_selected_i3_vertical_integer_working.md', '4473d3bb3afc3b66a5b25c2249fe53f31fdb5e55', 19802),
    ('notes/part3_e6_selected_i3_working.md', 'c13b3da4ff1db643c0922906200386325686329f', 26293),
    ('notes/part3_e6_selected_infinity_moving_c2_working.md', 'a6c000a239db7d95f88ec2792d8afaa54c383830', 12474),
    ('notes/part3_physical_line_corrigendum_working.md', '5a7e92d547233be599ebc37c7b5c3e0269a7dcec', 20642),
    ('notes/part3_source_cusp_shear_pontryagin_working.md', '4a12ec18d51dd8e027c040cec491c84e1828f06d', 28054),
    ('notes/part3_source_zero_double_loop_product_working.md', '442974e8a3b78d4540ec27325ed9a9ef51b6b387', 22504),
    ('notes/part3_source_zero_equivariant_resolution_audit.md', 'ced267e8393fb282e05e9c65d8062271d4c391e2', 9520),
    ('notes/part3_source_zero_vertical_pair_working.md', '44d828d69c91fcd15f07a1e9e7a4d07fc0e97538', 23372),
    ('records/blind_audit_e6_selected_i3_moving_c2.json', '57533bdd70cd65aa9b0c80a18c55194f5eb6dd67', 2035),
    ('records/checks_audit_e6_selected_i3_moving_cap.json', '2087c319784c54d2f0e68e5306a3c77abd842d6f', 1980),
    ('records/fourfold_audit_e6_selected_i3_native_reset.json', 'c21f611a884f6a303dc0538de4ef623c228e1cc4', 3423),
    ('records/root_audit_e6_selected_i3_transfer_flop.json', '44ea64ca7163034ef05e04c1991ae3920155caa9', 2603),
    ('records/root_audit_e6_selected_i3_vertical_fans.json', '596a106d9b146833e36186b8af49734371501c4c', 1791),
)

PROGRAMS = (
    'code/part3/e6_selected_i3_infinity_fan.py',
    'code/part3/e6_selected_i3_common_fan.py',
    'code/part3/e6_selected_i3_corner_lifts.py',
    'code/part3/e6_selected_i3_p_one_cayley.py',
    'code/part3/e6_selected_i3_generic_corner_index.py',
    'code/part3/e6_selected_i3_fixed_faces.py',
    'code/part3/e6_selected_i3_fixed_curve_normals.py',
    'code/part3/e6_selected_i3_fixed_surfaces.py',
    'code/part3/e6_selected_i3_p_one_lower.py',
    'code/part3/e6_selected_i3_lower_relative.py',
    'code/part3/e6_selected_i3_moving_star.py',
    'code/part3/e6_selected_i3_moving_cap.py',
    'code/part3_root/e6_selected_i3_moving_c2.py',
    'code/part3/e6_selected_i3_outer_transfer.py',
    'code/part3/e6_selected_i3_first_flop.py',
    'code/part3_root/e6_selected_i3_vertical_integer.py',
    'code/part3/e6_selected_i3_vertical_fans.py',
    'code/part3/e6_selected_i3_all_fans.py',
    'code/part3_root/e6_selected_i3_all28_peer.py',
)
COMMON = 'code/part3/e6_selected_i3_common_fan.json'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify_source(path, blob, size):
    data = path.read_bytes()
    assert len(data) == size, (path, 'byte length')
    actual = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    assert actual == blob, (path, 'Git blob', actual, blob)
    assert b'\r' not in data, (path, 'LF source')
    return data


def retrieve(reference):
    for relative, blob, size in FILES:
        dest = reference / relative
        if not dest.exists():
            url = f'https://raw.githubusercontent.com/{REPOSITORY}/{COMMIT}/{REPOSITORY_ROOT}{relative}'
            data = urllib.request.urlopen(url, timeout=60).read()
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        verify_source(dest, blob, size)
    print(f'Pinned input byte/blob verification: {len(FILES)} files; commit {COMMIT}')


def differences(a, b, path=()):
    assert type(a) is type(b), (path, 'type change')
    if isinstance(a, dict):
        assert list(a) == list(b), (path, 'key/order change')
        return sum((differences(a[k], b[k], path + (k,)) for k in a), [])
    if isinstance(a, list):
        assert len(a) == len(b), (path, 'length change')
        return sum((differences(x, y, path + (i,)) for i, (x, y) in enumerate(zip(a, b))), [])
    return [] if a == b else [(path, a, b)]


def set_field(data, path, value):
    for key in path[:-1]:
        data = data[key]
    data[path[-1]] = value


def serialization(data, original):
    options = ({'indent': 2}, {'separators': (',', ':')})
    found = [option for option in options if (json.dumps(data, **option) + '\n').encode() == original]
    assert found, 'Unrecognized exact JSON serialization'
    return found[0]


def metadata_field(path):
    if path in (('utc',), ('seconds',), ('corner_sha256',), ('input_sha256',),
                ('local_star_input_sha256',), ('primary_sha256',)):
        return True
    return (len(path) == 2 and path[0] in ('inputs', 'input_sha256', 'dependencies')
            and isinstance(path[1], str) and path[1].startswith('code/part3/')
            and path[1].endswith('.json'))


def compare_record(relative, original, regenerated):
    old_bytes, new_bytes = original.read_bytes(), regenerated.read_bytes()
    old, new = json.loads(old_bytes), json.loads(new_bytes)
    changes = differences(old, new)
    for path, before, after in changes:
        assert metadata_field(path), (relative, path, 'mathematical field differs')
        print('EXACT FIELD MAP', json.dumps({'file': relative, 'path': path, 'old': before, 'new': after}))
    reverse, forward = copy.deepcopy(new), copy.deepcopy(old)
    for path, before, after in changes:
        set_field(reverse, path, before)
        set_field(forward, path, after)
    assert reverse == old and forward == new
    old_style, new_style = serialization(old, old_bytes), serialization(new, new_bytes)
    assert (json.dumps(reverse, **old_style) + '\n').encode() == old_bytes
    assert (json.dumps(forward, **new_style) + '\n').encode() == new_bytes
    print(f'EXACT TWO-WAY BYTE COMPARISON {relative}: {len(changes)} recorded execution fields; all mathematical entries equal')
    return len(changes)


def run(reference, replay):
    for relative, _, _ in FILES:
        dest = replay / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(reference / relative, dest)
    logs = replay / 'logs'
    logs.mkdir(parents=True, exist_ok=True)
    for relative in PROGRAMS:
        script = replay / relative
        # Each upstream script retains its original filename, __file__, imports,
        # formulae and input bytes.  Scripts run in dependency order.
        result = subprocess.run([sys.executable, str(script)], cwd=replay,
                                capture_output=True, text=True, check=False)
        output = result.stdout + result.stderr
        (logs / (script.name + '.out')).write_text(output, newline='\n')
        assert result.returncode == 0, (relative, result.returncode, output[-2000:])
        print(f'ORIGINAL PROGRAM PASS {relative}')
        if relative == COMMON.replace('.json', '.py'):
            fresh = replay / 'generated' / COMMON
            fresh.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(replay / COMMON, fresh)
            compare_record(COMMON, reference / COMMON, fresh)
            # The original scripts bind downstream inputs by SHA.  Preserve the
            # freshly generated bytes above, then feed the byte-exact original
            # common JSON to descendants.  Its only changed field is elapsed
            # seconds; the inverse map above proves the complete equality.
            shutil.copyfile(reference / COMMON, replay / COMMON)


def assemble(replay):
    def read(relative):
        return json.loads((replay / ('code/' + relative + '.json')).read_bytes())
    curves = read('part3/e6_selected_i3_fixed_curve_normals')
    surfaces = read('part3/e6_selected_i3_fixed_surfaces')
    lower = read('part3/e6_selected_i3_lower_relative')
    moving = read('part3_root/e6_selected_i3_moving_c2')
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
    fans = read('part3/e6_selected_i3_all_fans')
    peer = read('part3_root/e6_selected_i3_all28_peer')
    assert fans['entry_bound'] == 18 and fans['unimodular_inputs'] == 6504
    assert fans['canonical_fans'] == 814 and len(fans['all28_witnesses']) == 28
    print('EXACT FRACTION ASSEMBLY', json.dumps({
        'compact_pair': list(map(str, compact)), 'lower_pair': list(map(str, low)),
        'moving_minus_reference_pair': list(map(str, move)), 'inner_pair': list(map(str, inner)),
        'physical_pair': list(map(str, physical)), 'native_pair': list(map(str, native)),
        'source_index': 8, 'all_fan_checks': fans['checks'], 'all28_peer_status': peer['status']}))


def verify(reference, replay):
    source_count = 0
    for relative, blob, size in FILES:
        if relative.endswith('.py'):
            data = verify_source(replay / relative, blob, size)
            print('ORIGINAL PROGRAM SOURCE', json.dumps({'repository_path': REPOSITORY_ROOT + relative,
                  'sha256': sha(data), 'packaged_name': prefixed(relative)}))
            source_count += 1
    print(f'Executed/imported original program bytes retained: {source_count}')
    compared = fresh_only = mapped = 0
    for relative in PROGRAMS:
        output = relative.replace('.py', '.json')
        fresh = replay / ('generated/' + output if output == COMMON else output)
        assert fresh.exists(), fresh
        data = json.loads(fresh.read_bytes())
        assert data['status'].startswith('PASS'), (output, data['status'])
        log = replay / 'logs' / (Path(relative).name + '.out')
        assert log.exists() and log.stat().st_size > 0, log
        original = reference / output
        if original.exists():
            mapped += compare_record(output, original, fresh)
            compared += 1
        else:
            fresh_only += 1
            print(f'NEW ORIGINAL-PROGRAM OUTPUT {output}: raw earlier output absent at the pinned directory; upstream/downstream full records and producer tests checked')
    assemble(replay)
    print(f'PASS: {len(PROGRAMS)} original producers; {compared} complete original-record byte comparisons under {mapped} reversible execution-field substitutions; {fresh_only} newly recovered outputs.')


def prefixed(relative):
    assert relative.startswith('code/')
    return 'S6_SERIES_PUBLISH_' + relative.removeprefix('code/').replace('/', '_')


def package(reference, replay, dest):
    dest.mkdir(parents=True, exist_ok=True)
    for relative, _, _ in FILES:
        if relative.endswith('.py'):
            shutil.copyfile(replay / relative, dest / prefixed(relative))
    for relative in PROGRAMS:
        output = relative.replace('.py', '.json')
        fresh = replay / ('generated/' + output if output == COMMON else output)
        shutil.copyfile(fresh, dest / prefixed(output))
        shutil.copyfile(replay / 'logs' / (Path(relative).name + '.out'), dest / (prefixed(relative) + '.out'))
    print(f'PACKAGED: {dest}; exact original programs, raw regenerated outputs and actual stdout; source notes and earlier output copies are retrieved by the driver.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work-root', required=True, type=Path)
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--package', type=Path)
    args = parser.parse_args()
    reference, replay = args.work_root / 'reference', args.work_root / 'replay'
    retrieve(reference)
    if args.run:
        run(reference, replay)
    verify(reference, replay)
    if args.package:
        package(reference, replay, args.package)


if __name__ == '__main__':
    main()
