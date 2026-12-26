#!/usr/bin/env python3
"""One acid, three scales: water, dimethyl sulfoxide and the gas. Get the sources and check the typed numbers.

usage:
  python3 -I fetch.py DIR       get the tables of Reich and Bordwell and 19 pages of the NIST WebBook to DIR, and compare
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24. The WebBook asks for a wait of five seconds between two pages.
"""

import csv
import hashlib
import html
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PDF = "pka-compilation-reich-bordwell.pdf"
REICH = "https://organicchemistrydata.org/hansreich/resources/pka/pka_data/" + PDF
WEBBOOK = "https://webbook.nist.gov/cgi/cbook.cgi?Units=SI&Mask=8&ID="
EV, RT = 96.48533, 8.314462618e-3 * 298.15              # kJ/mol for one eV; kJ/mol
HYDROGEN = (217.998, 13.59844)                          # heat of the atom in kJ/mol, ionization energy in eV

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name, folder="extract"):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def column(name, value):
    return {r["acid"]: float(r[value]) for r in table(name)}


def sums():
    """The names with "/" are files of this folder; the other one is the file of the source."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def check():
    if table("dmso") != table("dmso", "typed-again"):
        fault("dmso: the two typings differ")
    water, dmso, gas = column("water", "pKa"), column("dmso", "pKa"), column("gas", "heat_kJ_per_mol")
    lab = [a for a in water if a in dmso and a in gas]
    print(f"{len(water)} acids in water, {len(dmso)} in dimethyl sulfoxide, {len(gas)} in the gas, {len(lab)} in all three")
    chain = ["methanol", "ethanol", "2-methylpropan-2-ol"]
    for where, up in ((water, 1), (dmso, 1), (gas, -1)):
        v = [up * where[a] for a in chain]
        if v != sorted(v):
            fault("the order of the three alcohols")
    for r in table("ladders"):
        v = [float(r[a]) for a in ("methanol", "ethanol", "propan-2-ol", "2-methylpropan-2-ol")]
        print(f"{r['paper']}, {r['quantity']}: from methanol to tert-butanol {v[0] - v[-1]:.0f} kJ/mol")
        if v != sorted(v, reverse=True) or not 22 < v[0] - v[-1] < 30:
            fault(r["paper"])
    for r in table("halides"):
        heat = {k: float(v) for k, v in r.items() if k != "halogen"}
        bond = HYDROGEN[0] + heat["heat_X"] - heat["heat_HX"]
        cycle = bond + EV * (HYDROGEN[1] - heat["electron_affinity_eV"])
        liquid = heat["water_pKa"] * RT * math.log(10) - heat["gas_gibbs"]
        print(f"H{r['halogen']}: bond {bond:.1f}, the cycle gives {cycle:.1f}, measured {heat['gas_heat']:.1f}; water gives back {-liquid:.0f}")
        if abs(cycle - heat["gas_heat"]) > 1:
            fault(f"H{r['halogen']}: the cycle does not close")
    for ion in ("hydroxide", "methoxide", "chloride"):
        v = [float(r["heat_kJ_per_mol"]) for r in table("waters") if r["ion"] == ion]
        if v != sorted(v, reverse=True):
            fault(f"{ion}: a later molecule of water is held better than an earlier one")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def get(url, path):
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as got, open(path, "wb") as f:
            f.write(got.read())
        time.sleep(5)


def compare(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    get(REICH, path)
    if sha256(path) != sums()[PDF]:
        fault(f"{PDF} is not the file of 2026-12-24; compare the numbers by eye")
    for r in table("gas"):
        if not r["id"]:
            continue
        path = os.path.join(out, r["id"] + ".html")
        get(WEBBOOK + r["id"], path)
        with open(path, encoding="utf-8", errors="ignore") as f:
            text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read())))
        paper = "Average of 6" if r["from"] == "mean of 6" else r["from"]
        value = re.escape(r["heat_kJ_per_mol"]) + r"\.?0?"
        value += r" ± " + re.escape(r["error"]) + r"\.? " if r["error"] else " "
        if not re.search(value + r"kJ/mol (?:(?!kJ/mol).){0,40}" + re.escape(paper), text):
            fault(f"{r['acid']}: {r['heat_kJ_per_mol']} of {paper} is not on its page")
    print("compared with the sources")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    check()
    if args[0] != "--check":
        compare(args[0])
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
