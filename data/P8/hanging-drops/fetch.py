"""Fetch the source of the data set hanging-drops and check the numbers.

R. A. Pfeufer, data on Rodare, 2023, https://doi.org/10.14278/rodare.2303, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       read two files from the network, make the tables in DIR and compare them with extract/
  python3 -I fetch.py --check   check the tables only, without the network

Each file is a list of fits, one row for each picture of a hanging drop. We keep the number of the picture, the volume, the error of the
outline, the tension and the time from the first row. For water all rows stay, and for the soap every tenth.
Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import io
import os
import statistics
import sys
import urllib.request

URL = "https://rodare.hzdr.de/record/2303/files/{}?download=1"
FILES = {"water.csv": ("h2o-ift2.txt", "H2O_IFT2.txt", 1), "soap.csv": ("c10-ph5-5-ift-1.txt", "C10_pH5%2C5_IFT_1.txt", 10)}
HEAD = ["picture", "t_s", "V_uL", "error_um", "gamma_mN_m"]
HERE = os.path.dirname(os.path.abspath(__file__))

faults = []


def fault(words):
    faults.append(words)
    print("fault:", words)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def make(raw, step):
    rows, start = [HEAD], None
    lines = [line.split("\t") for line in raw.decode("latin-1").splitlines()]
    lines = [c for c in lines if len(c) >= 10 and c[0].isdigit()]
    for c in lines[::step]:
        error, volume, gamma, age = (float(c[i].replace(",", ".")) for i in (2, 3, 8, 9))
        start = age if start is None else start
        rows.append([c[0], f"{(age - start) / 1000:.1f}", f"{volume:.2f}", f"{error:.2f}", f"{gamma:.2f}"])
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def check():
    water, soap = table("water.csv"), table("soap.csv")
    first = [r["gamma_mN_m"] for r in water if 13.5 < r["V_uL"] < 14.2]
    second = [r["gamma_mN_m"] for r in water if r["picture"] >= 1113]
    if len(water) != 273 or len(first) != 27 or len(second) != 223:
        fault("the number of the rows is not the one of the text")
    if abs(statistics.median(first) - 54.63) > 0.005 or abs(statistics.median(second) - 74.84) > 0.005:
        fault("the medians are not the ones of the text")
    late = [r for r in soap if r["V_uL"] > 16.5]
    if not late[0]["gamma_mN_m"] > late[-1]["gamma_mN_m"] + 4:
        fault("the tension of the drop with soap does not fall")
    print(f"water: {len(first)} pictures at {statistics.median(first)} and {len(second)} at {statistics.median(second)} mN/m; soap: {len(soap)} rows")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, (source, key, step) in FILES.items():
        request = urllib.request.Request(URL.format(key), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=100) as answer:
            raw = answer.read()
        if hashlib.sha256(raw).hexdigest() != want[source]:
            fault(f"{key} is not the file that was read for this data set")
        made = make(raw, step)
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(made)
        path = os.path.join(HERE, "extract", name)
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != made:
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
