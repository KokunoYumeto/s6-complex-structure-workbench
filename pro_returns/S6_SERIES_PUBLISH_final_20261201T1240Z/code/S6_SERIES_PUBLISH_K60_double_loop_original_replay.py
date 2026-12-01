#!/usr/bin/env python3
"""Replay the unchanged indexed K60 program at its recorded historical scope."""
from pathlib import Path
import argparse
import contextlib
import datetime
import hashlib
import io
import json
import runpy
import tempfile

A = Path(__file__).resolve().parent
P = 'S6_SERIES_PUBLISH_K60_double_loop_'
DIGEST = 'd7b98eea8ced4041164f8279eecf1f9ce69e453134a23710281635c37fbd4b78'
CLOCK = '2026-11-28T23:28:00+00:00'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = (A / (P + 'original.py')).read_bytes()
    assert len(raw) == 10352 and len(raw.splitlines()) == 265
    assert hashlib.sha256(raw).hexdigest() == DIGEST
    with tempfile.TemporaryDirectory(prefix='S6_SERIES_PUBLISH_K60_original_') as directory:
        root = Path(directory)
        folder = root / 'code/part3'
        folder.mkdir(parents=True)
        source = folder / 'source_zero_double_loop_product.py'
        source.write_bytes(raw)
        genuine = datetime.datetime
        recorded = genuine.fromisoformat(CLOCK)
        class RecordedDatetime(genuine):
            @classmethod
            def now(cls, tz=None):
                return recorded.astimezone(tz) if tz is not None else recorded.replace(tzinfo=None)
        capture = io.StringIO()
        try:
            datetime.datetime = RecordedDatetime
            with contextlib.redirect_stdout(capture):
                runpy.run_path(str(source), run_name='__main__')
        finally:
            datetime.datetime = genuine
        data = (folder / 'source_zero_double_loop_product.json').read_bytes()
        out = (folder / 'source_zero_double_loop_product.out').read_bytes()
        stdout = capture.getvalue().encode()
    report = json.loads(data)
    assert report['utc'] == CLOCK and report['status'] == 'PASS_EXACT_IDENTITIES'
    assert report['checks'] == len(report['check_names']) == 59
    assert report['signed_parameter_tuple_count'] == len(report['sample_instances']) == 64
    assert report['fan_object_count'] == 128 and report['kernel_of_doubling'] == [0, 14]
    assert len(report['paired_return_alternatives']) == 32
    for row in report['sample_instances']:
        av = row['a']
        assert row['native_C2_pair'] == [2-2*av, 2*av]
        assert row['single_native_C2_pair'] == [1-av, av]
        assert row['literal_forward_line_exponent'] == 2*row['n']*row['k']
    for row in report['paired_return_alternatives']:
        scalar = 0 if row['a'] == 1 else 1-3*row['p']
        assert row['scalar_A'] == scalar
        assert row['pair_sum'] == (-row['a'] + 2*row['k']*scalar) % 28
        assert row['two_allowed_pairs'] == [[(-row['a'] + row['k']*scalar + 14*e) % 28,
                                            (row['k']*scalar + 14*e) % 28] for e in (0, 1)]
        assert row['e_selected'] is False
    assert report['paired_symbolic'] == '(-a+k*A_scalar+14e,k*A_scalar+14e), e in {0,1}'
    assert report['geometric_audit_status'] == 'PASS root and checks'
    assert report['individual_source_zero_class_assigned'] is False
    assert report['division_in_Theta7_used'] is False
    assert out == stdout
    for suffix, value in [('original.json', data), ('original.out', out), ('original.stdout', stdout)]:
        path = A / (P + suffix)
        if args.check:
            assert path.read_bytes() == value
        else:
            path.write_bytes(value)
    print(stdout.decode(), end='')
    print('PASS: unchanged indexed10352-byte265-line original; all59 identities,64 signed tuples/128 fan objects,32 historical paired rows and full JSON/out/stdout reproduced at the recorded report clock.')
    print('SCOPE: the original reduced scalar1-3p, paired formula(-a+kA+14e,kA+14e), and original proof/audit declarations are preserved as historical output fields. They do not supply the current corrected physical pair or new geometric, independent or root proof credit. No historical-output byte equality is asserted.')


if __name__ == '__main__':
    main()
