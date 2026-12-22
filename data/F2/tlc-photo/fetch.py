#!/usr/bin/env python3
"""Heights on the photograph photos/tlc-under-uv.jpg: check the typed numbers, or measure the photograph again.

usage:
  python3 -I fetch.py --check     check the files of this folder and the checksum of the photograph
  python3 -I fetch.py --measure   measure the photograph again and compare (needs numpy and Pillow)
"""

import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO = os.path.join(HERE, "..", "..", "..", "photos", "tlc-under-uv.jpg")
CUTS = (30, 50, 70)            # a pixel belongs to a spot if it is darker than this percentage of the darkest place
LANES = {"S": 198, "E": 326, "S+E": 450, "G": 583}      # the middle of each lane, in pixels from the left
BOXES = {                      # left, top, right and bottom of a box round each spot, chosen by eye
    ("S", "low"): (150, 1110, 250, 1220),
    ("E", "high"): (270, 630, 385, 745), ("E", "middle"): (270, 1000, 385, 1090),
    ("S+E", "high"): (405, 630, 505, 735), ("S+E", "middle"): (405, 995, 495, 1085), ("S+E", "low"): (400, 1110, 500, 1215),
    ("G", "high"): (535, 610, 650, 720), ("G", "middle"): (540, 975, 630, 1070), ("G", "low"): (535, 1095, 630, 1200),
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def check():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (line.split() for line in f):
            path = PHOTO if name == "tlc-under-uv.jpg" else os.path.join(HERE, name)
            if sha256(path) != want:
                fault(f"{name}: the checksum differs")
    lines = {r["lane"]: r for r in table("lines")}
    if set(lines) != set(LANES):
        fault("lines.csv has other lanes")
    spots = table("spots")
    if {(r["lane"], r["spot"]) for r in spots} != set(BOXES):
        fault("spots.csv has other spots")
    for r in spots:
        front, start = (int(lines[r["lane"]][k]) for k in ("front_px", "start_px"))
        for cut in CUTS:
            if not front < int(r[f"cut{cut}_px"]) < start:
                fault(f"lane {r['lane']}, {r['spot']}: the spot is not between the front and the start")
    print(f"tlc-photo: {len(lines)} lanes and {len(spots)} spots")


def measure():
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view
    from PIL import Image

    grey = np.asarray(Image.open(PHOTO).convert("RGB")).astype(float).sum(2)

    def line(x, top, bottom):
        """The darkest row of a strip seven pixels wide, against the mean of the 31 rows around it."""
        col = grey[top:bottom, x - 3:x + 4].mean(1)
        around = np.convolve(np.pad(col, 15, mode="edge"), np.ones(31) / 31, "valid")
        return top + int((around - col).argmax())

    def middles(box):
        """The middle of the darkness, after the ground around the spot is taken away as a plane."""
        x0, y0, x1, y1 = box
        part = grey[y0:y1, x0:x1]
        h, w = part.shape
        y, x = np.mgrid[:h, :w]
        rim = (x < 7) | (x >= w - 7) | (y < 7) | (y >= h - 7)
        plane, *_ = np.linalg.lstsq(np.c_[x[rim], y[rim], np.ones(rim.sum())], part[rim], rcond=None)
        dark = plane[0] * x + plane[1] * y + plane[2] - part
        smooth = np.zeros_like(dark)
        smooth[4:-4, 4:-4] = sliding_window_view(dark, (9, 9)).mean((2, 3))
        out = []
        for cut in CUTS:
            m = smooth > cut / 100 * smooth.max()
            out.append(round(float((y * smooth * m).sum() / (smooth * m).sum() + y0)))
        return out

    lines = {n: (line(x, 335, 420), line(x, 1465, 1530)) for n, x in LANES.items()}
    spots = {k: middles(b) for k, b in BOXES.items()}
    return lines, spots


def main(args):
    if args not in (["--check"], ["--measure"]):
        print(__doc__)
        return 2
    check()
    if args == ["--measure"]:
        lines, spots = measure()
        for r in table("lines"):
            if lines[r["lane"]] != (int(r["front_px"]), int(r["start_px"])):
                fault(f"lane {r['lane']}: measured {lines[r['lane']]}")
        for r in table("spots"):
            if spots[r["lane"], r["spot"]] != [int(r[f"cut{c}_px"]) for c in CUTS]:
                fault(f"lane {r['lane']}, {r['spot']}: measured {spots[r['lane'], r['spot']]}")
        print("measured again")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
