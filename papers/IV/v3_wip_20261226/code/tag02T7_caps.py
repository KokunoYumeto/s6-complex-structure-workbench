"""Selected caps, characteristic pairs and directed fan words in 02T7, 02T8, 02TA and 02TB.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import runpy

CODE=Path(__file__).resolve().parent/'selected_caps'
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    (CODE.parents[1]/'results'/'selected_caps').mkdir(parents=True,exist_ok=True)
    for name in ('fans', 'cap_maps', 'inverses', 'fan_words', 'affine', 'chern', 'products'):
        print(name,flush=True)
        runpy.run_path(str(CODE/(name+'.py')),run_name='__main__')
