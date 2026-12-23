"""Fetch the source of the data set bz-cell and check the numbers.

S. Agostini and others, "Experimental dataset for hypothesis-driven experimentation and bayesian optimization of the
Belousov-Zhabotinsky reaction", Zenodo (2026), doi:10.5281/zenodo.24685778, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download the archive QC.zip to DIR (4 MB), make the two tables again, compare them, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write extract/signals.csv and extract/peaks.csv

The archive has one folder for each of five control runs of one mixture. This program takes two files of each: the voltage
that the instrument wrote (about 145 readings in a second) and the list of peaks that the program of the authors found.
Date of the first download: 2026-12-23.

The checks: the times go up in equal steps, each period is the time between two peaks of the list, and the median of the
periods of each run has the value that Chapter 14 of P4 prints.
"""

import csv
import hashlib
import os
import statistics
import sys
import urllib.request
import zipfile

URL = "https://zenodo.org/records/24685778/files/QC.zip?download=1"
ZIP = "QC.zip"
HERE = os.path.dirname(os.path.abspath(__file__))
SIGNALS, PEAKS = (os.path.join(HERE, "extract", n) for n in ("signals.csv", "peaks.csv"))
RUNS = ("MOBO 1", "MOBO 2", "MOBO 3", "LLM", "MOBO + LLM")   # the folders of the archive, in the order of their dates
RAW, FOUND = "/dmm_raw_06_run.txt", "/figures/oscillations_06_run.csv"
STEP = 0.2                                                   # s, one value of signals.csv is a mean over this time
MEDIANS = (5.51, 5.46, 5.73, 5.33, 6.25)                     # s, as the chapter prints them

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def member(archive, run, end):
    """The text of the one file of a run with this ending."""
    names = [n for n in archive.namelist() if n.startswith(f"QC/{run}/") and n.endswith(end)]
    if len(names) != 1:
        raise SystemExit(f"{len(names)} files for run {run}, want 1")
    return archive.read(names[0]).decode("utf-8").splitlines()


def tables(path):
    """The two tables as text: the voltage as means over 0.2 s in mV, and the peaks."""
    columns, peaks = [], ["run,t_s,period_s"]
    with zipfile.ZipFile(path) as archive:
        for i, run in enumerate(RUNS, 1):
            rows = [tuple(map(float, r.split(","))) for r in member(archive, run, RAW)[1:] if r.strip()]
            start, bins = rows[0][0], {}
            for t, v in rows:
                bins.setdefault(int((t - start) / STEP), []).append(v)
            columns.append({k: 1000 * sum(v) / len(v) for k, v in bins.items()})
            for r in csv.DictReader(member(archive, run, FOUND)):
                peaks.append(f"{i},{float(r['t_peak_rel_s']):.2f},{float(r['period_s']):.3f}")
    last = min(max(c) for c in columns)                      # the last step of a run can be cut, so it stays out
    lines = ["t_s," + ",".join(f"run{i}_mV" for i in range(1, 6))]
    for k in range(last):
        cells = [f"{c[k]:.1f}" if k in c else "" for c in columns]
        lines.append(f"{(k + 0.5) * STEP:.1f}," + ",".join(cells))
    return "\n".join(lines) + "\n", "\n".join(peaks) + "\n"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def check():
    rows = list(csv.DictReader(read(SIGNALS).splitlines()))
    for i, r in enumerate(rows):
        if abs(float(r["t_s"]) - (i + 0.5) * STEP) > 0.051:
            fault(f"signals.csv, row {i + 1}: the time is {r['t_s']}")
    empty = sum(not v for r in rows for v in r.values())
    print(f"{len(rows)} times, {empty} empty cells, up to {rows[-1]['t_s']} s")
    if not 4400 < len(rows) < 4600:
        fault("the length of signals.csv")
    found = [[], [], [], [], []]
    for r in csv.DictReader(read(PEAKS).splitlines()):
        found[int(r["run"]) - 1].append((float(r["t_s"]), float(r["period_s"])))
    for i, (run, want) in enumerate(zip(found, MEDIANS, strict=True), 1):
        odd = sum(abs(b[0] - a[0] - b[1]) > 0.02 for a, b in zip(run, run[1:], strict=False))
        median = statistics.median(p for _, p in run)
        print(f"run {i}: {len(run)} peaks, median period {median:.2f} s, {odd} periods that are not the step from the last peak")
        if abs(median - want) > 0.006 or odd > 2:
            fault(f"run {i}")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, ZIP)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    want = {name: h for h, name in (row.split() for row in read(os.path.join(HERE, "SHA256SUMS")).splitlines())}
    if got != want.get(ZIP):
        fault("QC.zip is not the file of 2026-12-23")
    for name, text in zip((SIGNALS, PEAKS), tables(path), strict=True):
        if write:
            with open(name, "w", encoding="utf-8") as f:
                f.write(text)
        if read(name) != text:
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
