"""Fetch the source of the data set anilinium and check the numbers.

IUPAC Digitized pKa Dataset, version 2.4a, J. W. Zheng and O. Lafontant-Joseph, 2026, doi:10.5281/zenodo.7236452.
Copyright of IUPAC, CC BY-NC 4.0.

usage:
  python3 -I fetch.py DIR       download the table to DIR (7 MB) and compare all values with their records
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "iupac_high-confidence_v2_4.csv"
URL = "https://raw.githubusercontent.com/IUPAC/Dissociation-Constants/main/" + NAME
OFF = {("NO2", "across"), ("NH2", "across")}                 # the two guests that the line of the lab does not use

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    pairs = {}
    for r in table("guests.csv"):
        pairs.setdefault((r["guest"], r["place"]), {})[r["ring"]] = float(r["pKa"])
    if len(pairs) != 10 or any(sorted(p) != ["aniline", "benzoic acid"] for p in pairs.values()):
        fault("each guest needs a value on both rings")
    on = [(p["benzoic acid"], p["aniline"]) for g, p in pairs.items() if g not in OFF]
    n = len(on)
    mx, my = sum(x for x, _ in on) / n, sum(y for _, y in on) / n
    wide = sum((x - mx) ** 2 for x, _ in on)
    slope = sum((x - mx) * (y - my) for x, y in on) / wide
    start = my - slope * mx
    scatter = math.sqrt(sum((y - start - slope * x) ** 2 for x, y in on) / (n - 2))
    print(f"line through {n} guests: slope {slope:.2f} with an error of {scatter / math.sqrt(wide):.2f}, scatter {scatter:.2f}")
    if abs(slope - 2.86) > 0.01 or abs(scatter - 0.13) > 0.005:
        fault("the line of the lab")
    for g in sorted(OFF):
        told = start + slope * pairs[g]["benzoic acid"]
        print(f"{g[0]} {g[1]}: the line says {told:.2f}, measured {pairs[g]['aniline']:.2f}")
    bases = table("partners.csv")
    values = [float(r["pKa"]) for r in bases]
    if len(bases) != 18 or values != sorted(values, reverse=True):
        fault("the partners, from the strongest base to the weakest")
    same = {r["base"]: float(r["pKa"]) for r in bases}
    if same["aniline"] != pairs["H", "none"]["aniline"] or same["4-nitroaniline"] != pairs["NO2", "across"]["aniline"]:
        fault("one base with two values in the two tables")


def compare(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as answer, open(path, "wb") as f:
            f.write(answer.read())
    with open(path, "rb") as f:
        found = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        if f"{found}  {NAME}" not in f.read():
            print("note: the file on the net is not the file of 2026-12-24")
    with open(path, encoding="utf-8") as f:
        source = list(csv.DictReader(f))
    for r in table("guests.csv") + table("partners.csv"):
        same = [s for s in source if s["unique_ID"] == r["record"] and s["pka_type"] == r["constant"] and s["ref"] == r["paper"]
                and s["T"] and float(s["T"]) == float(r.get("t_C") or 25) and (s["assessment"].lower() or "none") == r["assessment"]]
        if not any(float(s["pka_value"]) == float(r["pKa"]) for s in same):
            fault(f"{r.get('base') or r['guest']}: {r['pKa']} is not in {r['record']}")
    print("compared with the source")


def main(args):
    if not args:
        print(__doc__)
        return 2
    check()
    if args[0] != "--check":
        compare(args[0])
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
