"""Compare complete rendered RGB page bytes; this operation earns no reading credit."""

import argparse
import csv
import datetime
import hashlib
import json
import multiprocessing
from pathlib import Path

import fitz


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def start_worker(baseline, current, dpi):
    global old_pdf, new_pdf, scale
    old_pdf = fitz.open(baseline)
    new_pdf = fitz.open(current)
    scale = fitz.Matrix(dpi / 72, dpi / 72)


def compare_page(index):
    if index >= len(old_pdf):
        return index + 1, "added"
    if index >= len(new_pdf):
        return index + 1, "removed"
    a = old_pdf[index].get_pixmap(
        matrix=scale, colorspace=fitz.csRGB, alpha=False, annots=True
    )
    b = new_pdf[index].get_pixmap(
        matrix=scale, colorspace=fitz.csRGB, alpha=False, annots=True
    )
    dimensions_equal = (a.width, a.height, a.n, a.stride, a.alpha) == (
        b.width, b.height, b.n, b.stride, b.alpha
    )
    identical = dimensions_equal and a.samples == b.samples
    return index + 1, "identical" if identical else "changed"


def ranges(pages):
    result = []
    for page in pages:
        if result and page == result[-1][1] + 1:
            result[-1][1] = page
        else:
            result.append([page, page])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline")
    parser.add_argument("current")
    parser.add_argument("output")
    parser.add_argument("--baseline-sha256", required=True)
    parser.add_argument("--current-sha256", required=True)
    parser.add_argument("--dpi", type=int, default=140)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    assert sha256(args.baseline) == args.baseline_sha256
    assert sha256(args.current) == args.current_sha256
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    assert not (output / "page_comparison.tsv").exists()
    assert not (output / "counts.json").exists()
    counts = []
    for name in (args.baseline, args.current):
        with fitz.open(name) as pdf:
            counts.append(len(pdf))
            for index, page in enumerate(pdf):
                assert page.cropbox == page.mediabox, (name, index + 1, "cropped MediaBox")
                assert page.rotation == 0, (name, index + 1, "unexpected rotation")
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with multiprocessing.Pool(
        processes=args.workers,
        initializer=start_worker,
        initargs=(args.baseline, args.current, args.dpi),
    ) as pool:
        rows = []
        for row in pool.imap(compare_page, range(max(counts)), chunksize=4):
            rows.append(row)
            if len(rows) % 100 == 0:
                print(f"Compared {len(rows)}/{max(counts)} complete pages", flush=True)
    assert sha256(args.baseline) == args.baseline_sha256
    assert sha256(args.current) == args.current_sha256
    with (output / "page_comparison.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["page", "status"])
        writer.writerows(rows)
    groups = {key: [p for p, status in rows if status == key]
              for key in ("identical", "changed", "added", "removed")}
    result = {
        "started_utc": started,
        "finished_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "baseline_sha256": args.baseline_sha256,
        "current_sha256": args.current_sha256,
        "baseline_pages": counts[0],
        "current_pages": counts[1],
        "renderer": f"PyMuPDF {fitz.VersionBind}; MuPDF {fitz.VersionFitz}",
        "rendering": {
            "dpi": args.dpi,
            "colorspace": "RGB",
            "alpha": False,
            "annotations": True,
            "full_mediabox": True,
            "all_cropboxes_equal_mediaboxes": True,
            "all_rotations_zero": True,
            "comparison": "Direct dimensions, channels, stride, alpha and complete pixel-byte equality at the same physical page index; no clipping or text comparison.",
        },
        "counts": {key: len(pages) for key, pages in groups.items()},
        "ranges": {key: ranges(pages) for key, pages in groups.items()},
        "credit": "Mechanical comparison only; no new page reading or mathematical verification.",
    }
    (output / "counts.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
