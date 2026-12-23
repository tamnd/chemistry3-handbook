"""Fetch the source of the data set frere-enzyme and check the numbers.

J.-M. Frère, O. Verlaine and A. Matagne, "The measurement of true initial rates is not always absolutely necessary to estimate
enzyme kinetic parameters", Scientific Reports 13, 15053 (2023), doi:10.1038/s41598-023-41805-y. Data: doi:10.5281/zenodo.10059024,
licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download the 18 files to DIR, read them, compare them with the extract, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the two files of extract/

The 18 files lie in Data.zip, which has 136 megabytes. The program asks the server only for the pieces of the archive that it
needs, about one megabyte. Date of the first download: 2026-12-23. Needs nothing but Python.

The checks: 18 runs, a reading each 3 seconds, an absorbance that never falls by more than the noise, and the end of each run
gives a start concentration within 12 percent of the one that the authors name.
"""

import csv
import io
import os
import re
import sys
import urllib.request
import zipfile

URL = "https://zenodo.org/records/10059024/files/Data.zip?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "extract", "runs.csv")
READ = os.path.join(HERE, "extract", "readings.csv")
NOMINAL = {"2": 11.1, "4": 22.1, "6": 35.0, "8": 52.2, "10": 64.0}
NAMES = ["201", "202", "203", "204", "205", "401", "402", "403", "404", "601", "602", "603", "604", "801", "802", "1001", "1002", "1003"]
EACH = 6
PER_UM = 0.015

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def number(text):
    """The files write 1.091.667 for 1.091667 and 0,217 for 0.217."""
    text = text.strip().replace(",", ".")
    if text.count(".") > 1:
        first, *rest = text.split(".")
        text = first + "." + "".join(rest)
    return float(text)


def read_run(text):
    """The readings (minutes, absorbance) of one file, and the reading after everything has reacted."""
    points, end, inside = [], None, False
    for line in text.splitlines():
        cells = line.split(";")
        if cells[0] == "min":
            inside = True
        elif cells[0].strip().startswith("final"):
            end = number(cells[1])
        elif inside and len(cells) > 1 and re.fullmatch(r"[\d.,]+", cells[0]) and re.fullmatch(r"[\d.,]+", cells[1]):
            points.append((number(cells[0]), number(cells[1])))
    return points, end


class Remote(io.RawIOBase):
    """A file on a server that is read in pieces."""

    def __init__(self):
        self.at = 0
        _, head = self.ask(0, 0)
        self.size = int(head["Content-Range"].split("/")[1])

    def ask(self, first, last):
        head = {"User-Agent": "chemistry3-handbook-fetch", "Range": f"bytes={first}-{last}"}
        with urllib.request.urlopen(urllib.request.Request(URL, headers=head), timeout=60) as r:
            if r.status != 206:
                raise OSError("the server does not send pieces")
            return r.read(), r.headers

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.at

    def seek(self, offset, whence=0):
        self.at = offset + (0, self.at, self.size)[whence]
        return self.at

    def readinto(self, buffer):
        if self.at >= self.size:
            return 0
        piece, _ = self.ask(self.at, min(self.size, self.at + len(buffer)) - 1)
        buffer[: len(piece)] = piece
        self.at += len(piece)
        return len(piece)


def make_extract(folder):
    runs, readings = ["run,start_uM,absorbance_end"], ["run,time_s,absorbance"]
    for name in NAMES:
        with open(os.path.join(folder, f"vo{name}.csv"), encoding="latin-1") as f:
            points, end = read_run(f.read())
        runs.append(f"{name},{NOMINAL[name[:-2]]},{end:g}")
        for t, a in points[::EACH]:
            readings.append(f"{name},{t * 60:.1f},{a:.4f}")
    return "\n".join(runs) + "\n", "\n".join(readings) + "\n"


def check():
    with open(RUNS, encoding="utf-8") as f:
        runs = {r["run"]: (float(r["start_uM"]), float(r["absorbance_end"])) for r in csv.DictReader(f)}
    data = {}
    with open(READ, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            data.setdefault(r["run"], []).append((float(r["time_s"]), float(r["absorbance"])))
    if list(runs) != NAMES or list(data) != NAMES:
        fault("the runs are not the 18 runs of the paper")
        return
    for name, points in data.items():
        start, end = runs[name]
        if any(abs(b[0] - a[0] - 3) > 0.15 for a, b in zip(points, points[1:])):
            fault(f"run {name}: the times are not 3 s apart")
        if any(b[1] < a[1] - 0.001 for a, b in zip(points, points[1:])):
            fault(f"run {name}: the absorbance falls")
        found = (end - points[0][1]) / PER_UM
        if abs(found / start - 1) > 0.12:
            fault(f"run {name}: the end gives {found:.1f} uM, and the paper has {start}")
    print(f"18 runs, {sum(map(len, data.values()))} readings; each end fits the start that the authors name")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    missing = [n for n in NAMES if not os.path.exists(os.path.join(out, f"vo{n}.csv"))]
    if missing:
        with zipfile.ZipFile(io.BufferedReader(Remote(), 1 << 18)) as z:
            for n in missing:
                with open(os.path.join(out, f"vo{n}.csv"), "wb") as f:
                    f.write(z.read(f"Data/Experimental_Data/vo{n}.csv"))
    for name, text in zip((RUNS, READ), make_extract(out)):
        if write:
            with open(name, "w", encoding="utf-8") as f:
                f.write(text)
        with open(name, encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{os.path.basename(name)} is not what the archive gives")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
