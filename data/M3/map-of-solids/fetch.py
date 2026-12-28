#!/usr/bin/env python3
"""Twenty-two solids for the property maps of volume M3 (Table B): density, modulus and strength.

usage:
  python3 -I fetch.py            print the table with the four indices of Chapter 5
  python3 -I fetch.py --check    the same, for the check of the data folders; no network
  python3 -I fetch.py FOLDER     get the pages of the handbooks and the summary of NIST, for a look with your own eyes
"""

import csv
import hashlib
import os
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
INCH, POUND = 2.54, 453.59237  # cm, g
KSI = 6.894757293168  # MPa
ARCHIVE = "https://archive.org/download/{}/page/n{}_w1100.jpg"
FILES = {
    "steel.jpg": ARCHIVE.format("DTIC_ADA295150", 49),
    "aluminium.jpg": ARCHIVE.format("DTIC_ADA295150", 528),
    "magnesium.jpg": ARCHIVE.format("DTIC_ADA295150", 788),
    "titanium.jpg": ARCHIVE.format("DTIC_ADA322636", 57),
    "oak.jpg": ARCHIVE.format("wood-handbook-fpl-gtr-282-2021_202612", 121),
    "pine.jpg": ARCHIVE.format("wood-handbook-fpl-gtr-282-2021_202612", 122),
    "balsa.jpg": ARCHIVE.format("wood-handbook-fpl-gtr-282-2021_202612", 133),
    "alumina.html": "https://srdata.nist.gov/CeramicDataPortal/Pds/Scdaos",
}


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if x[0] != "#"))


def middle(row, what):
    """One number for a range: the root of the product of its ends, which is the middle on paper with powers of ten."""
    a, b = row[what + "_low"], row[what + "_high"]
    return (float(a) * float(b)) ** 0.5 if a else None


def solids():
    """The table by the letters of each solid: density in g/cm3, modulus in GPa, strength in MPa."""
    return {r["letters"]: dict(r, rho=middle(r, "density"), E=middle(r, "modulus"), strength=middle(r, "strength")) for r in rows("solids.csv")}


def handbook():
    """The values of the handbooks in g/cm3, GPa and MPa. A wood has its density from the specific gravity with 12 percent of water."""
    turn = {"lb/in3": POUND / INCH**3, "Msi": KSI, "ksi": KSI, "MPa": 1e-3, "kPa": 1e-3, "g/cm3": 1, "GPa": 1}
    out = {}
    for r in rows("handbook.csv"):
        one, v = out.setdefault(r["solid"], {}), float(r["value"])
        if r["quantity"] == "gravity":
            if r["solid"] == "balsa":  # the volume of the table is the one of fresh wood: equation 4-13 of the handbook
                v /= 1 - 0.265 * v * (1 - 12 / 30)
            one["density"] = 1.12 * v
        else:
            one[r["quantity"]] = v if (r["quantity"], r["unit"]) == ("strength", "MPa") else v * turn[r["unit"]]
    return out


def close(a, b, digits):
    return f"{a:.{digits}g}" == f"{b:.{digits}g}"


def checks():
    table = {r["solid"]: r for r in solids().values()}
    assert len(table) == 22
    for name, v in handbook().items():
        r = table[name]
        assert abs(v["density"] / r["rho"] - 1) < 0.025, name
        assert close(v["modulus"], r["E"], 3) or close(v["modulus"], r["E"], 2), name
        assert abs(v["strength"] / r["strength"] - 1) < 0.003, name
    s = solids()
    assert [round(s[k]["E"] / s[k]["rho"], 1) for k in ("St", "Al", "Ti", "Mg")] == [25.4, 25.2, 24.8, 25.3]
    assert [round(s[k]["E"] ** 0.5 / s[k]["rho"], 2) for k in ("St", "Al", "Ti", "Mg", "Pi", "CF")] == [1.80, 3.05, 2.37, 3.78, 6.59, 8.41]


def allowed(url):
    p = urllib.robotparser.RobotFileParser()
    host = "/".join(url.split("/")[:3])
    try:
        request = urllib.request.Request(host + "/robots.txt", headers={"User-Agent": "textbook-check/1.0"})
        with urllib.request.urlopen(request, timeout=60) as r:
            p.parse(r.read().decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError as e:
        return e.code == 404
    return p.can_fetch("textbook-check/1.0", url)


def get(folder):
    for name, url in FILES.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            if not allowed(url):
                print(name, "is closed to programs")
                continue
            request = urllib.request.Request(url, headers={"User-Agent": "textbook-check/1.0"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(5)
        with open(path, "rb") as f:
            print(name, hashlib.sha256(f.read()).hexdigest())


def main():
    checks()
    for k, r in solids().items():
        e, d, y = r["E"], r["rho"], r["strength"]
        last = f"{y ** (2 / 3) / d:7.3g}" if y else "      -"
        print(f"{k} {r['solid']:27s} {d:6.3g} g/cm3 {e:9.3g} GPa   M1 {e / d:8.3g}  M2 {e**0.5 / d:6.3g}  M3 {e ** (1 / 3) / d:6.3g}  M4 {last}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        get(sys.argv[1])
    main()
