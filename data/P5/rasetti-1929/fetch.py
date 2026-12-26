"""Fetch the sources of the data set rasetti-1929 and check the numbers.

F. Rasetti, "On the Raman Effect in Diatomic Gases", Proceedings of the National Academy of Sciences 15, 234-237 (1929), and
"On the Raman Effect in Diatomic Gases. II", the same volume, 515-519 (1929).

usage:
  python3 -I fetch.py DIR       download the images of the pages 236 and 517 to DIR, measure the teeth again (this needs numpy
                                and Pillow), then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-25. The Internet Archive makes these images from its scan on request. If it makes them in
another way one day, the checksum of page 517 changes, and the measured places may move by some tenths of a pixel.

The checks:
  * the table of page 236 is the same in the two typings, and each shift is the lamp minus the new line within 2 cm-1;
  * the teeth of each gas have equal steps, and no half distance is more than 1 pixel away from a straight line;
  * the turning constant from the teeth is within 2 percent of the constant of today;
  * the first tooth stands at 1.25 steps for oxygen and at 0.75 steps for nitrogen, after whole steps are taken away.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ITEM = "https://archive.org/download/sim_proceedings-of-the-national-academy-of-sciences-usa_1929-"
PAGES = {"page-236.jpg": ITEM + "03-15_15_3/page/leaf73_w900.jpg", "page-517.jpg": ITEM + "06-15_15_6/page/leaf66_w2400.jpg"}
LAMP = {"404.7": 24705, "435.8": 22938}                       # cm-1 in a vacuum
TODAY = {"N2": 1.9896, "O2": 1.4377}                          # cm-1, B of the lowest state, from data/Q1/diatomic-constants
# the place of each picture on the page (first column, first row), the rows of the gas, the lean of its lines in columns for each
# row, the first readable tooth on both sides, the step, the number of teeth, and
# how much darker than its surroundings a tooth must be, in steps of grey
PICTURE = {
    "N2": (1190, 1270, 322, 604, 0.003, 331.0, 262.2, 9.15, 6, 1.0),
    "O2": (380, 1270, 420, 620, -0.032, 338.8, 288.7, 7.42, 10, 0.2),
}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name, folder="extract"):
    with open(os.path.join(HERE, folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line(points):
    """Slope and start of the line of least squares."""
    n, x, y = len(points), sum(p[0] for p in points), sum(p[1] for p in points)
    slope = (n * sum(a * b for a, b in points) - x * y) / (n * sum(a * a for a, _ in points) - x * x)
    return slope, (y - slope * x) / n


def check():
    rows = table("table-of-1929.csv")
    if rows != table("table-of-1929.csv", "typed-again"):
        fault("the two typings differ")
    for r in rows:
        if abs(LAMP[r["lamp_nm"]] - int(r["raman_cm-1"]) - int(r["shift_cm-1"])) > 2:
            fault(f"{r['gas']} with {r['lamp_nm']} nm: the shift does not fit")
    scale = {r["gas"]: float(r["cm-1_per_pixel"]) for r in table("scale.csv")}
    for gas, first in (("N2", 0.75), ("O2", 1.25)):
        half = [(int(r["tooth"]), (float(r["right_px"]) - float(r["left_px"])) / 2) for r in table("teeth.csv")
                if r["gas"] == gas and r["left_px"] and r["right_px"]]
        step, start = line(half)
        constant = step * scale[gas] / 8
        print(f"{gas}: {len(half)} pairs of teeth, step {step:.2f} pixels, {step * scale[gas]:.2f} cm-1, B = {constant:.3f} cm-1,"
              f" first pair at {start / step:.2f} steps")
        if max(abs(h - start - step * n) for n, h in half) > 1:
            fault(f"{gas}: a tooth is off the line")
        if abs(constant / TODAY[gas] - 1) > 0.02:
            fault(f"{gas}: B is too far from the value of today")
        if abs((start / step - first + 0.5) % 1 - 0.5) > 0.1:
            fault(f"{gas}: the first tooth does not stand at {first} steps and whole steps")


def measure(path):
    """The darkness along each picture and the places of its teeth, both in columns of the page image, counted from the left edge
    of the picture."""
    import numpy as np
    from PIL import Image
    page = np.asarray(Image.open(path).convert("L"), float)
    out = {}
    for gas, (left, top, first, last, lean, right_tooth, left_tooth, step, count, least) in PICTURE.items():
        part = page[top + first : top + last, left : left + 620]
        x = np.arange(part.shape[1])
        mean = np.mean([np.interp(x + lean * (r - (last - first) / 2), x, row) for r, row in enumerate(part)], axis=0)
        smooth = np.convolve(mean, np.array([-3, 12, 17, 12, -3]) / 35, "same")
        dark = []
        for i in range(3, len(x) - 3):
            around = min(smooth[max(0, i - 7) : i + 1].max(), smooth[i : i + 8].max())
            if smooth[i] == smooth[i - 3 : i + 4].min() and around - smooth[i] > least:
                a, b, _ = np.polyfit(x[i - 2 : i + 3] - i, smooth[i - 2 : i + 3], 2)
                dark.append(i - b / (2 * a))

        def near(place, dark=dark):
            best = min(dark, key=lambda d: abs(d - place))
            return f"{best:.1f}" if abs(best - place) < 2.6 else ""

        out[gas] = mean, [(near(left_tooth - step * n), near(right_tooth + step * n)) for n in range(count)]
    return out


def compare(folder):
    os.makedirs(folder, exist_ok=True)
    for name, address in PAGES.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            request = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=180) as reply, open(path, "wb") as f:
                f.write(reply.read())
    path = os.path.join(folder, "page-517.jpg")
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        known = {w[1]: w[0] for w in (row.split() for row in f) if len(w) == 2}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != known.get("page-517.jpg"):
            print("note: the image of page 517 is not the one of 2026-12-25")
    found = measure(path)
    for r in table("teeth.csv"):
        for side, new in zip(("left_px", "right_px"), found[r["gas"]][1][int(r["tooth"])], strict=True):
            if bool(new) != bool(r[side]) or (new and abs(float(new) - float(r[side])) > 0.3):
                fault(f"{r['gas']}, tooth {r['tooth']}, {side}: measured {new or 'nothing'}, in the table {r[side] or 'nothing'}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
