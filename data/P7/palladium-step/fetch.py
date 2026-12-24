"""Fetch the source of the data set palladium-step and check the numbers.

G. Guardi, M. Seiler, S. Wagner, A. Pundt, data on Zenodo, 2025, https://zenodo.org/records/17543696, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       read two files from the network, make the tables in DIR and compare them with extract/
  python3 -I fetch.py --check   check the tables only, without the network

Each file has one row for each 0.2 s of a run with several steps of the voltage. We cut a run into its steps, count the time of a step
from the last row before it, and keep about twenty rows for each factor of ten in the time. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import io
import math
import os
import sys
import urllib.request

BASE = "https://zenodo.org/records/17543696/files/"
FILES = {55: "Fig.6_and_10_Pd55%C2%B5m-current.txt", 25: "Fig.10_Pd25%C2%B5m-current.txt"}      # the thickness of the foil in micrometres
SUMS = {55: "palladium-55um-current.txt", 25: "palladium-25um-current.txt"}                     # the names in SHA256SUMS
HERE = os.path.dirname(os.path.abspath(__file__))
POINTS, STEPS = "currents.csv", "steps.csv"
ROWS = 20                                   # for each factor of ten in the time

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(raw):
    """(seconds, milliamperes) of a file with decimal commas, a time in hours and two lines before the numbers."""
    rows = []
    for line in raw.decode("latin-1").splitlines()[2:]:
        cells = line.replace(",", ".").split()
        if len(cells) == 2:
            rows.append((3600 * float(cells[0]), float(cells[1])))
    return rows


def steps(rows):
    """The steps of a run: lists of (seconds after the step, milliamperes). The first row lies before the first step.
    A later step begins where the current changes its sign."""
    cuts = [1, *(k for k in range(2, len(rows)) if rows[k - 1][1] * rows[k][1] < 0)]
    out = []
    for a, b in zip(cuts, [*cuts[1:], len(rows)]):
        zero = rows[a - 1][0]
        out.append([(t - zero, i) for t, i in rows[a:b]])
    return out


def tables(runs):
    points, whole = [["foil_um", "step", "direction", "t_s", "I_mA"]], [["foil_um", "step", "direction", "seconds", "charge_mC", "I_end_mA"]]
    for foil in sorted(runs, reverse=True):
        for n, step in enumerate(steps(runs[foil]), 1):
            way = "in" if step[0][1] < 0 else "out"
            charge = sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(step, step[1:]))
            whole.append([str(foil), str(n), way, f"{step[-1][0]:.0f}", f"{charge:.1f}", f"{step[-1][1]:.4f}"])
            aims = [0.2 * 10 ** (k / ROWS) for k in range(1 + int(ROWS * math.log10(step[-1][0] / 0.2)))]
            kept = {min(range(len(step)), key=lambda q: abs(math.log(step[q][0] / aim))) for aim in aims}
            for m in sorted({*kept, len(step) - 1}):
                points.append([str(foil), str(n), way, f"{step[m][0]:.2f}", f"{step[m][1]:.5g}"])
    return {POINTS: text(points), STEPS: text(whole)}


def text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    points, whole = table(POINTS), table(STEPS)
    for w in whole:
        mine = [(float(p["t_s"]), float(p["I_mA"])) for p in points if (p["foil_um"], p["step"]) == (w["foil_um"], w["step"])]
        sign = -1 if w["direction"] == "in" else 1
        if any(sign * i <= 0 for _, i in mine) or [t for t, _ in mine] != sorted(t for t, _ in mine):
            fault(f"foil {w['foil_um']}, step {w['step']}: a wrong sign or a wrong order")
        rough = sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(mine, mine[1:]))
        if abs(rough / float(w["charge_mC"]) - 1) > 0.01:
            fault(f"foil {w['foil_um']}, step {w['step']}: the points do not give the charge")
    out = [w for w in whole if w["direction"] == "out"]
    for a, b in zip(whole[::2], whole[1::2]):
        if (a["foil_um"], a["direction"], b["direction"]) != (b["foil_um"], "in", "out") or float(b["charge_mC"]) >= -float(a["charge_mC"]):
            fault("a step out does not follow its step in, or gives more charge than went in")
    print(f"{len(points)} points of {len(whole)} steps, {len(out)} of them out of the foil; each gives back less charge than the step before it took")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    runs = {}
    for foil, name in FILES.items():
        request = urllib.request.Request(BASE + name + "?download=1", headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=100) as answer:
            raw = answer.read()
        if hashlib.sha256(raw).hexdigest() != want[SUMS[foil]]:
            fault(f"the source for {foil} um is not the file that was read for this data set")
        runs[foil] = read(raw)
    for name, made in tables(runs).items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(made)
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != made:
                fault(f"the table {name} that comes out of the source is not the one in extract/")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
