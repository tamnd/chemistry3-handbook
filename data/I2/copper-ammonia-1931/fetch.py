#!/usr/bin/env python3
"""Tables of J. Bjerrum, 1931, 1932 and 1945: get the three papers and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the three papers to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://gymarkiv.sdu.dk/MFM/kdvs/"
PAPERS = {"mfm-11-5.pdf": "mfm%2010-19/", "mfm-11-10.pdf": "mfm%2010-19/", "mfm-22-7.pdf": "mfm%2020-29/"}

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


def sums():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def shares(steps, free):
    terms, beta = [1.0], 0.0
    for n, k in enumerate(steps, 1):
        beta += k
        terms.append(10 ** beta * free ** n)
    return [t / sum(terms) for t in terms]


def mean(steps, free):
    return sum(n * s for n, s in enumerate(shares(steps, free)))


def check():
    steps = {}
    for r in table("steps"):
        steps.setdefault((r["metal"], r["ligand"]), []).append(float(r["log_k"]))
    copper, zinc = steps["Cu", "ammonia"], steps["Zn", "en"]
    for r in table("glasses"):
        metal, ligand, free, held = (float(r[k]) for k in ("copper_total", "ammonia_total", "ammonia_free", "held_for_each_copper"))
        if abs((ligand - free) / metal - held) > 0.003 * held + 0.001:
            fault(f"glass {r['number']}: the balance does not give the number of the paper")
        if abs(mean(copper, free) - held) > 0.05:
            fault(f"glass {r['number']}: the constants do not give the number of the paper")
    for r in table("zinc-en"):
        metal, ligand, other, held, p = (float(r[k]) for k in ("zinc_total", "en_total", "en_not_held_by_zinc", "held_for_each_zinc", "minus_log_free_en"))
        if abs((ligand - other) / metal - held) > 0.012:
            fault(f"zinc {r['number']}: the balance does not give the number of the paper")
        if abs(mean(zinc, 10 ** -p) - held) > 0.06:
            fault(f"zinc {r['number']}: the constants do not give the number of the paper")
    single = {int(r["ammonia_on_the_ion"]): r for r in table("single-ions")}
    for r in table("light"):
        part = shares(copper, float(r["ammonia_free"]))
        for wave in [k for k in r if k.startswith("nm")]:
            have = [single[n][wave] for n in range(6)]
            if not r[wave] or any(part[n] > 0.02 and not have[n] for n in range(6)):
                continue
            seen, sum_ = float(r[wave]), math.fsum(p * float(h or 0) for p, h in zip(part, have))
            if abs(seen - sum_) > 0.05 * seen + 0.35:
                fault(f"mixture {r['mixture']} at {wave}: {seen} and {sum_:.2f}")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")
    print("glasses, zinc and light compared with the constants")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = sums()
    for name, folder in PAPERS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + folder + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(3)
        if sha256(path) != want[name]:
            fault(f"{name} is not the file of 2026-12-24; compare the numbers by eye")
    print(f"{len(PAPERS)} papers in {out}")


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
