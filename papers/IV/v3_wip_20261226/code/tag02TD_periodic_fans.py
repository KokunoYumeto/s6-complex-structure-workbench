"""Periodic fans and directed classes for order-three returns with good caps.

Fan, normal, class and dictionary calculations: GPT-6.0 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from hashlib import sha256
from pathlib import Path
import runpy
import sys

CODE = Path(__file__).resolve().parent / 'periodic_fans'
OUT = CODE.parents[1] / 'results' / 'periodic_fans'
EXPECTED = {
    "common_reconstruction.json": "d561e27b2c9f37be360ec3c95eefd810674c0e8e79a3b6558a09910ef7d17d78",
    "end_reconstruction_infinity.json": "7a4f4272f4867d0ba5825ed406d7f1e122405d01fb7e2ff4904dfecfbffe1486",
    "end_reconstruction_one.json": "d414520f1b35876ecec561d7d547db5fc9710abee0575419057c22f9745b6ef3",
    "end_reconstruction_zero.json": "fc528a923c7c05fabcd20fc4ae26c472535b65da4591e9efe63fa7e5546c0271",
    "algebra.json": "55abec62b0b3b6006030383351505bef57d6aa5d07a548756f7881da47c0c59e",
    "normal_reconstruction.json": "b9cc511d39a1be9d45eea09c836a91e46149840bd27d8df0d5f2007c16fb9496",
    "surface_contractions.json": "459f7d2f5ed25d444c74117aa05dbf3b9c35f703040e889578fa25416e124304"
}

def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    OUT.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(CODE))
    for name in ('reconstruct_common', 'reconstruct_ends', 'compute_normals', 'recheck_fans', 'check_surface_contractions', 'read_reconstruction'):
        print(name, flush=True)
        runpy.run_path(str(CODE / (name + '.py')), run_name='__main__')
    for file, target in EXPECTED.items():
        # The numerical tables are UTF-8. Normalize CRLF on Windows.
        data = (OUT / file).read_text(encoding='utf-8')
        assert sha256(data.encode('utf-8')).hexdigest() == target, file
    print('All seven geometric and algebraic tables agree.')

if __name__ == '__main__':
    main()
