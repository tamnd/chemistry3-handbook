"""Fetch the source of the data set soil-1971 and check the numbers.

W. J. Schwerdtfeger, Polarization Measurements as Related to Corrosion of Underground Steel Piling, J. Res. Natl. Bur. Stand. 75C (1971), 107.

usage:
  python3 -I fetch.py DIR       download the scan to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24.

The checks:
  * i0 is again Ip Iq / (Ip + Iq), within the last printed digit, but for the two rows that CITATION.md names;
  * the days fit the dates within three days, but for one row that CITATION.md names;
  * 25 mg for each mA and day, summed from reading to reading, give the printed masses;
  * the last mass of each table is that of the list of pipes.
"""

import csv
import datetime
import hashlib
import os
import sys
import urllib.request

SOURCE = "jresv75Cn2p107.pdf"
URL = "https://archive.org/download/jresv75Cn2p107/jresv75Cn2p107.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
START = {"F8": "1960-04-05", "E8": "1960-04-06", "D8": "1960-03-30", "C8": "1960-03-29"}
ODD = {("C8", "1966-05-10"), ("C8", "1966-11-11")}      # i0 is printed as .01, and the two currents give .02

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows, pipes = table("readings"), {r["specimen"]: r for r in table("pipes")}
    if len(rows) != 80 or len(pipes) != 16:
        fault("there must be 80 readings and 16 pipes")
    for name, begin in START.items():
        day0, total, before, last = datetime.date.fromisoformat(begin), 0.0, 0, None
        for r in (x for x in rows if x["specimen"] == name):
            days, i0, where = int(r["days"]), float(r["i0_mA"]), f"{name} {r['date']}"
            if (name, days) != ("F8", 2180) and abs((datetime.date.fromisoformat(r["date"]) - day0).days - days) > 3:
                fault(f"{where}: the days do not fit the date")
            p = float(r["Ip_mA"])
            q = float(r["Iq_mA"]) if r["Iq_mA"] else None if r["Iq_times_Ip"] == ">>" else p * float(r["Iq_times_Ip"])
            again = p if q is None else p * q / (p + q)
            unit = 10 ** -len(r["i0_mA"].partition(".")[2])
            if (name, r["date"]) not in ODD and abs(again - i0) > 0.65 * unit:
                fault(f"{where}: i0 is {i0}, and the currents give {again:.3f}")
            total += 0.025 * (days - before) * (i0 if last is None else (i0 + last) / 2)
            before, last = days, i0
            if abs(total - float(r["mass_calculated_g"])) > 2 and (name, days) != ("E8", 308):
                fault(f"{where}: the mass is {r['mass_calculated_g']} g, and the sum is {total:.1f}")
        if abs(total - float(pipes[name]["mass_calculated_g"])) > 3:
            fault(f"{name}: the sum does not meet the list of pipes")
        print(f"{name}: {total:.1f} g from our sum, {pipes[name]['mass_calculated_g']} g in the paper, {pipes[name]['mass_weighed_g']} g weighed")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    print("the scan is the file of the first download" if sha256(path) == want[SOURCE] else "note: the scan is not byte for byte the file of the first download")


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
