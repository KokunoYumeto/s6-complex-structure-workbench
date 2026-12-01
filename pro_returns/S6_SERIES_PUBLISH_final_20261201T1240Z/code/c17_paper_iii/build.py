"""Build Paper III in an isolated kernel and report the actual diagnostics."""
from pathlib import Path
import argparse
import hashlib
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

parser = argparse.ArgumentParser()
parser.add_argument("kernel", choices=("legacy", "current"))
parser.add_argument("--start", type=int, default=1)
args = parser.parse_args()
out = HERE / ("build_" + args.kernel)
out.mkdir(exist_ok=True)
wrapper = ROOT / "code/c17_tex/code" / ("pdflatex_" + args.kernel + ".py")
source = ROOT / "S6_SERIES_PUBLISH_III.tex"
identity = hashlib.sha256(source.read_bytes()).hexdigest()
previous = None
for i in range(args.start, args.start + 6):
    stdout = HERE / f"{args.kernel}_pass{i}.out"
    stderr = HERE / f"{args.kernel}_pass{i}.err"
    assert not stdout.exists() and not stderr.exists(), "Preserve earlier compiler streams"
    with stdout.open("wb") as so, stderr.open("wb") as se:
        result = subprocess.run([sys.executable, str(wrapper), "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "-synctex=1", "-output-directory=" + str(out), str(source)], cwd=ROOT, stdout=so, stderr=se)
    log = (out / "S6_SERIES_PUBLISH_III.log").read_text(errors="replace")
    (HERE / f"{args.kernel}_pass{i}.log").write_text(log)
    assert hashlib.sha256(source.read_bytes()).hexdigest() == identity, "Source changed during build"
    errors = re.findall(r"^!.*|^.*\.tex:\d+:.*", log, re.M)
    over = re.findall(r"Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\)", log)
    undefined = re.findall(r"^.*(?:Reference|Citation).*undefined.*$|^.*There were undefined.*$", log, re.M)
    fonts = re.findall(r"^.*(?:Missing character|LaTeX Font Warning|not loadable|Font .* not found).*$", log, re.M)
    anchors = re.findall(r"^.*(?:destination with the same identifier|has been referenced but does not exist).*$", log, re.M)
    rerun = re.findall(r"^.*(?:Rerun to get|Rerun LaTeX|Label\(s\) may have changed).*$", log, re.M)
    print("pass", i, "exit", result.returncode, "errors", len(errors), "overfull", len(over), ">2pt", sum(float(x) > 2 for x in over), "max", max(map(float,over),default=0), "undefined", len(undefined), "fonts", len(fonts), "anchors", len(anchors), "rerun", len(rerun), flush=True)
    if result.returncode:
        print("\n".join(errors), flush=True)
        sys.exit(result.returncode)
    state = tuple((out / ("S6_SERIES_PUBLISH_III" + ext)).read_bytes() for ext in (".aux", ".toc", ".out"))
    if state == previous and not undefined and not rerun:
        break
    previous = state
else:
    raise RuntimeError("Auxiliary files did not converge")
print(subprocess.run(["pdfinfo", str(out / "S6_SERIES_PUBLISH_III.pdf")], capture_output=True, text=True, check=True).stdout)
print("Source SHA-256", identity)
print("PDF SHA-256", hashlib.sha256((out / "S6_SERIES_PUBLISH_III.pdf").read_bytes()).hexdigest())
print("This compiler check grants no image-reading or proof-check credit.")
sys.exit(2 if errors or undefined or fonts or anchors or any(float(x)>2 for x in over) else 0)
