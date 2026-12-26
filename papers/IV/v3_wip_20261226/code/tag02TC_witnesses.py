"""Witness words of 02TC and chart comparisons in 02TC and 02TE.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import runpy

CODE=Path(__file__).resolve().parent/'selected_fans'
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    (CODE.parents[1]/'results'/'selected_fans').mkdir(parents=True,exist_ok=True)
    for name in ('witnesses', 'characters', 'comparison'):
        print(name,flush=True)
        runpy.run_path(str(CODE/(name+'.py')),run_name='__main__')
