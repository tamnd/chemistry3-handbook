#!/usr/bin/env python3
"""Combustion calorimetry of H. C. Dickinson, 1915: get the scan and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://nvlpubs.nist.gov/nistpubs/bulletin/11/nbsbulletinv11n2p189_A2b.pdf"
NAMES = ("electric", "combustion", "sheets", "means")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are the sources."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def get(url, path):
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(5)


def near(what, got, printed, within):
    if abs(got - printed) > within:
        fault(f"{what}: {got:.6g} from the other numbers and {printed} on the page")


def seconds(text):
    h, m, s = text.split(":")
    return 3600 * int(h) + 60 * int(m) + float(s)


def check():
    for name in NAMES:
        first, again = table("extract", name), table("typed-again", name)
        if first != again:
            fault(f"{name}: the two typings differ")
        print(f"{name}: {len(first)} rows, typed two times")
    sheet = {(r["run"], r["quantity"]): r["value"] for r in table("extract", "sheets")}
    for run in ("electric", "combustion"):
        rows = [(r["period"], seconds(r["time"]), float(r["ohm"])) for r in table("extract", run)]
        if any(b[1] <= a[1] for a, b in zip(rows, rows[1:])):
            fault(f"{run}: the clock runs back")
        value = lambda q: float(sheet[run, q])
        middle = seconds(sheet[run, "middle time"])
        before = [r for r in rows if r[0] == "before"]
        after = {r[1]: r[2] for r in rows if r[0] == "after"}
        # the end of the first period, and the reading of the last period that the page takes
        t1, r1 = before[-1][1:]
        t2 = seconds("3:02:00" if run == "electric" else "1:58:34")
        near(run + " start corrected", r1 + value("rate before") * (middle - t1), value("start corrected"), 0.000015)
        near(run + " end corrected", after[t2] + value("rate after") * (t2 - middle), value("end corrected"), 0.000015)
        near(run + " difference", value("end corrected") - value("start corrected"), value("difference"), 0.000006)
        slope = (r1 - before[0][2]) / (t1 - before[0][1])
        near(run + " rate before", slope, value("rate before"), 0.02 * slope)
    e, c = (lambda q: float(sheet["electric", q])), (lambda q: float(sheet["combustion", q]))
    near("energy", e("volts") * e("amperes") * e("time of heating"), e("energy"), 1.5)
    near("electric rise", 10 * e("difference") * e("degrees for 0.1 ohm"), e("rise"), 0.0001)
    near("heat capacity", e("energy") / e("rise"), e("heat capacity"), 2)
    near("combustion rise", c("difference") * c("degrees for 1 ohm"), c("rise"), 0.0001)
    near("heat for 1 gram", (c("heat capacity") * c("rise") - c("correction")) / c("sample"), c("heat for 1 gram"), 0.1)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "dickinson.pdf")
    get(URL, path)
    if sha256(path) != sums()["dickinson.pdf"]:
        fault("the scan is not the file that was read for this data set; compare the values by eye")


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
