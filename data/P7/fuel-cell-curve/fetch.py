"""Fetch the source of the data set fuel-cell-curve and check the numbers.

E. Fensterle and others, "Spatially Resolved Current Density and Electrochemical Impedance Spectroscopy in PEM Fuel Cells",
data set on Zenodo, 2026, https://zenodo.org/records/19068126, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       read the file of 220 MB from the network, make the table in DIR and compare it with extract/
  python3 -I fetch.py --check   check the table only, without the network

The file has one row for each second of a run of four hours, and 904 columns. We keep one row for each step of the load: the mean of
its last 30 seconds. The file itself is not kept. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import io
import os
import statistics
import sys
import urllib.request

SOURCE = "Polcurve_Nominal_RHFC_BoL.csv"
URL = "https://zenodo.org/records/19068126/files/" + SOURCE + "?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = "load-points.csv"
LAST = 30                                   # seconds at the end of a step that go into the mean
SET, J, U = "I.S.set [A]", "j.S.act [A/cm2]", "U.S.AveCell [V]"
CELLS = [f"U{n} [V]" for n in (1, 2, 3, 4, 5, 7, 8, 9, 10, 11)]      # U6 is not a cell: it is the board that measures the current
MEANS = [(J, 5), (U, 4), ("low", 4), ("high", 4), ("T.Si.CL [°C]", 1), ("T.So.CL [°C]", 1), ("T.So.C [°C]", 1), ("Stoic.S.C [-]", 1)]
NAMES = ["step", "direction", "I_set_A", "seconds", "j_A_cm2", "U_V", "U_lowest_cell_V", "U_highest_cell_V", "T_water_in_C",
         "T_water_out_C", "T_air_out_C", "air_supply", "U_scatter_mV"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def steps(lines):
    """The steps of the load in the lines of the file: lists of rows with an equal set current."""
    head = [name.strip() for name in next(lines).lstrip("\ufeff").rstrip("\r\n").split(";")]
    place = {name: head.index(name) for name in [SET, J, U, *CELLS, *(n for n, _ in MEANS if "[" in n)]}
    found, now = [], []
    for line in lines:
        cells = line.rstrip("\r\n").split(";")
        if len(cells) <= max(place.values()):
            continue
        row = {name: float(cells[k]) for name, k in place.items()}
        row["low"], row["high"] = min(row[n] for n in CELLS), max(row[n] for n in CELLS)
        if now and now[-1][SET] != row[SET]:
            found.append(now)
            now = []
        now.append(row)
    return [s for s in [*found, now] if len(s) > 100]


def table(lines):
    """31 rows: from the largest load down to zero, and up again. The hour before and the test after the curve are left out."""
    curve = steps(lines)[1:-1]
    zero = next(k for k, s in enumerate(curve) if s[0][SET] == 0)
    out = [NAMES]
    for k, s in enumerate(curve):
        end = s[-LAST:]
        way = "down" if k < zero else "zero" if k == zero else "up"
        out.append([str(k + 1), way, f"{s[0][SET]:.1f}", str(len(s)),
                    *(f"{abs(statistics.mean(r[name] for r in end)):.{digits}f}" for name, digits in MEANS),
                    f"{1000 * statistics.stdev(r[U] for r in end):.2f}"])
    return out


def text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def check():
    with open(os.path.join(HERE, "extract", TABLE), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 31 or [r["direction"] for r in rows] != ["down"] * 15 + ["zero"] + ["up"] * 15:
        fault("the table needs 15 steps down, the zero and 15 steps up")
    for r in rows:
        if abs(float(r["I_set_A"]) / 280 - float(r["j_A_cm2"])) > 0.003:
            fault(f"step {r['step']}: the set current over 280 cm2 is not the current density")
        if not float(r["U_lowest_cell_V"]) <= float(r["U_V"]) <= float(r["U_highest_cell_V"]):
            fault(f"step {r['step']}: the mean does not lie between the lowest and the highest cell")
    for part, turn in ((rows[:16], -1), (rows[15:], 1)):
        volts = [float(r["U_V"]) for r in part][::-turn]
        if volts != sorted(volts):
            fault("the voltage does not fall with each step of the load")
    print(f"{len(rows)} steps of the load; each current density is the set current over 280 cm2, and the voltage falls with the load")


class Hashed:
    """The lines of an answer, with the number of bytes and the sum of all that went through."""

    def __init__(self, answer):
        self.answer, self.sum, self.bytes = answer, hashlib.sha256(), 0

    def __iter__(self):
        return self

    def __next__(self):
        line = self.answer.readline()
        if not line:
            raise StopIteration
        self.sum.update(line)
        self.bytes += len(line)
        return line.decode("utf-8")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    with urllib.request.urlopen(request, timeout=300) as answer:
        lines = Hashed(answer)
        made = text(table(lines))
    print(f"{lines.bytes} bytes read")
    if lines.sum.hexdigest() != want[SOURCE]:
        fault("the source is not the file that was read for this data set")
    with open(os.path.join(out, TABLE), "w", encoding="utf-8") as f:
        f.write(made)
    with open(os.path.join(HERE, "extract", TABLE), encoding="utf-8") as f:
        if f.read() != made:
            fault("the table that comes out of the source is not the one in extract/")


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
