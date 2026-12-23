"""Fetch the source of the data set cell-ageing, take the capacities out, and check the numbers.

J. Zhu and co-authors, "Data-driven capacity estimation of commercial lithium-ion batteries from voltage relaxation
(datasets)", Zenodo (2022), doi:10.5281/zenodo.6405084, the file Dataset_2_NCM_battery.zip (737 MB, 55 cells).

usage:
  python3 -I fetch.py DIR           download the source to DIR, read it, and compare with the files of extract/
  python3 -I fetch.py --write DIR   the same, and write the files of extract/
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-23. Reading all cells takes a few minutes, with four processes at once.

The capacity of a cycle is the largest discharge that the instrument has counted in it.
"""

import csv
import hashlib
import io
import multiprocessing
import os
import re
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "Dataset_2_NCM_battery.zip"
URL = f"https://zenodo.org/records/6405084/files/{SOURCE}"
CURVE, CURVE_CYCLE = "CY25-05_1-#5", 3
STEP = 10                                                 # every tenth cycle, and the first and the last one
MARKS = (1, 100, 200, 300, 400, 500)
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(header, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return out.getvalue()


def read_cell(job):
    """The capacity of each cycle in mAh, the time of the last row in days, and one discharge as pairs (mAh, V)."""
    path, member = job
    name = os.path.basename(member)[:-4]
    q, end, curve = {}, 0.0, []
    with zipfile.ZipFile(path) as z, z.open(member) as f:
        head = f.readline().decode("utf-8-sig").strip().split(",")
        at = {k: next(i for i, x in enumerate(head) if k in x) for k in ("time", "Ecell", "<I>", "Q discharge", "cycle")}
        for line in f:
            x = line.split(b",")
            try:
                k, out, end = int(float(x[at["cycle"]])), float(x[at["Q discharge"]]), float(x[at["time"]])
            except (ValueError, IndexError):
                continue
            if out > q.get(k, 0):
                q[k] = out
            if name == CURVE and k == CURVE_CYCLE and float(x[at["<I>"]]) < -1000:
                curve.append((out, float(x[at["Ecell"]])))
    return name, q, end / 86400, curve


def order(name):
    return tuple(int(x) for x in re.fullmatch(r"CY(\d+)-05_1-#(\d+)", name).groups())


def files(folder):
    path = os.path.join(folder, SOURCE)
    with zipfile.ZipFile(path) as z:
        jobs = [(path, m) for m in z.namelist() if m.endswith(".csv")]
    with multiprocessing.Pool(4) as pool:
        cells = sorted(pool.map(read_cell, jobs, chunksize=1), key=lambda c: order(c[0]))
    capacity, summary, volts = [], [], []
    for name, q, days, curve in cells:
        t, number = order(name)
        last = max(q)
        cell = f"{t}-{number}"
        capacity += [(cell, k, f"{q[k]:.1f}") for k in sorted(q) if k in (1, last) or k % STEP == 0]
        summary.append((cell, t, last, f"{days:.1f}", *(f"{q[k]:.1f}" if k in q else "" for k in MARKS), f"{q[last]:.1f}"))
        if curve:
            step = max(1, len(curve) // 70)
            volts = [(f"{a:.0f}", f"{v:.3f}") for a, v in curve[::step]]
            if curve[-1] != curve[::step][-1]:
                volts.append((f"{curve[-1][0]:.0f}", f"{curve[-1][1]:.3f}"))
    return {"capacity.csv": table(["cell", "cycle", "capacity_mAh"], capacity),
            "cells.csv": table(["cell", "temperature_C", "last_cycle", "days", *(f"mAh_{k}" for k in MARKS), "mAh_last"], summary),
            "voltage.csv": table(["discharged_mAh", "voltage_V"], volts)}


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    cells, curve = rows("cells.csv"), {}
    for r in rows("capacity.csv"):
        curve.setdefault(r["cell"], {})[int(r["cycle"])] = float(r["capacity_mAh"])
    count = [sum(r["temperature_C"] == t for r in cells) for t in ("25", "35", "45")]
    if count != [23, 4, 28] or set(curve) != {r["cell"] for r in cells}:
        fault(f"the cells at 25, 35 and 45 degrees C are {count}")
    for r in cells:
        q = curve[r["cell"]]
        if max(q) != int(r["last_cycle"]) or q[max(q)] != float(r["mAh_last"]):
            fault(f"the last cycle of cell {r['cell']}")
        for k in MARKS:
            if r[f"mAh_{k}"] and q[k] != float(r[f"mAh_{k}"]):
                fault(f"cycle {k} of cell {r['cell']}")
        if not 3000 < q[1] < 3500:
            fault(f"the first capacity of cell {r['cell']} is {q[1]}")
    v = [(float(r["discharged_mAh"]), float(r["voltage_V"])) for r in rows("voltage.csv")]
    if any(a[0] >= b[0] or a[1] <= b[1] for a, b in zip(v, v[1:], strict=False)):
        fault("the voltage does not fall all the way")
    done = {t: sorted(int(r["last_cycle"]) for r in cells if r["temperature_C"] == t and float(r["mAh_last"]) < 2520)
            for t in ("25", "35", "45")}
    print("cells that ran down to about 2500 mAh, and their last cycles:")
    for t, x in done.items():
        print(f"  {t} degrees C: {len(x)} cells, {x[0]} to {x[-1]} cycles, middle {x[len(x) // 2]}")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            while part := r.read(1 << 20):
                f.write(part)
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while part := f.read(1 << 20):
            h.update(part)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: x for x, name in (row.split() for row in f)}
    if h.hexdigest() != want[SOURCE]:
        fault(f"{SOURCE} is not the file that was read for this data set")
    for name, text in files(folder).items():
        target = os.path.join(HERE, "extract", name)
        if write:
            with open(target, "w", encoding="utf-8") as f:
                f.write(text)
            continue
        with open(target, encoding="utf-8") as f:
            if f.read() != text:
                fault(f"extract/{name} is not what the source says; run fetch.py --write DIR")


def main(args):
    write = args[:1] == ["--write"]
    if args != ["--check"]:
        if len(args) != 1 + write:
            print(__doc__)
            return 2
        fetch(args[-1], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
