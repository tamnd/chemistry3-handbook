#!/usr/bin/env python3
"""Thirty substances with their structure, and ten more without names: melting point, boiling point, density, water, current.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the 40 records of PubChem and the report on molten salts into FOLDER, one record every five
                              seconds, and look for each value that we took
"""

import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RECORD = "https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{}/JSON?heading=Experimental+Properties"
REPORT = "https://nvlpubs.nist.gov/nistpubs/legacy/NSRDS/nbsnsrds15.pdf"
KINDS = {"molecular": 10, "between": 1, "ionic": 8, "metallic": 7, "giant": 4}
# Two sources may differ by this share of the temperature above absolute zero.
CLOSE = 0.04
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def number(text):
    m = re.search(r"-?\d[\d,]*\.?\d*", text)
    return float(m[0].replace(",", ""))


def check():
    thirty, ten = table("thirty.csv"), table("unknowns.csv")
    count = {k: sum(r["kind"] == k for r in thirty) for k in KINDS}
    if count != KINDS or len(ten) != 10:
        fault(f"wrong number of rows: {count}, {len(ten)}")
    rows = {r["substance"]: r for r in thirty + ten}
    if len(rows) != 40:
        fault("a name stands twice")
    # Each printed value, rounded, is the value of the table.
    column = {"melts": "melts_C", "gas": "gas_C", "density": "density_g_cm3"}
    for p in table("as-printed.csv"):
        if p["field"] not in column or not re.search(r"\d", p["printed"]):
            continue
        ours, theirs = rows[p["substance"]][column[p["field"]]], number(p["printed"].split(": ")[-1])
        if not ours:
            fault(f"{p['substance']}: {p['field']} has a printed value and none in the table")
        elif p["field"] == "density":
            if abs(float(ours) / theirs - 1) > 0.011:
                fault(f"{p['substance']}: density {ours}, printed {theirs}")
        elif abs(float(ours) - theirs) > 0.51 and (p["substance"], ours) != ("aluminium chloride", "180"):
            fault(f"{p['substance']}: {p['field']} {ours}, printed {theirs}")
    # A second source for 43 values.
    second = table("second-source.csv")
    for s in second:
        a, b = float(rows[s["substance"]][column[s["field"]]]) + 273.15, float(s["value_C"]) + 273.15
        if abs(a / b - 1) > CLOSE:
            fault(f"{s['substance']}: {s['field']} is {a - 273.15:.0f} and {b - 273.15:.0f} degrees Celsius in the two sources")
    for r in rows.values():
        if r["melts_C"] and r["gas_C"] and float(r["melts_C"]) >= float(r["gas_C"]):
            fault(f"{r['substance']}: boils before it melts")
        if r["liquid_S_cm"] and (float(r["liquid_S_cm"]) > 1) != (r["liquid_conducts"] == "yes"):
            fault(f"{r['substance']}: the word for the current does not fit the number")
    print(f"{len(rows)} substances, {len(second)} values with a second source")


def fetch(out):
    os.makedirs(out, exist_ok=True)

    def get(url, path):
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
                f.write(page.read())
            time.sleep(5)
        with open(path, "rb") as f:
            return f.read()

    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    if hashlib.sha256(get(REPORT, os.path.join(out, "nbsnsrds15.pdf"))).hexdigest() != want["nbsnsrds15.pdf"]:
        fault("nbsnsrds15.pdf is not the file that we read")
    for p in table("as-printed.csv"):
        text = json.dumps(json.loads(get(RECORD.format(p["compound"]), os.path.join(out, p["compound"] + ".json"))), ensure_ascii=False)
        if p["printed"] not in text:
            fault(f"{p['substance']}: the record has no longer {p['printed']!r}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or (sys.argv[1].startswith("-") and sys.argv[1] != "--check"):
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
