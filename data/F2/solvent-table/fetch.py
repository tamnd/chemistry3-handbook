#!/usr/bin/env python3
"""Ten solvents: boiling point, flash point, the temperature at which the vapour catches fire by itself, vapour pressure,
density and heat of vaporization, from the records of PubChem.

Most columns are from one source, the International Chemical Safety Cards of ILO and WHO, as PubChem shows them. The second
value for the fire and the heat of vaporization are from the Hazardous Substances Data Bank (HSDB), and the density is from
the PAC Chemical Database of the U.S. Department of Energy.

usage:
  python3 -I fetch.py DIR       download the ten records to DIR, make the table again and compare
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import io
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "extract", "solvents.csv")
URL = "https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{}/JSON?heading=Experimental+Properties"
SOLVENTS = [("diethyl ether", 3283, "C4H10O"), ("dichloromethane", 6344, "CH2Cl2"), ("acetone", 180, "C3H6O"), ("methanol", 887, "CH4O"),
            ("hexane", 8058, "C6H14"), ("ethyl acetate", 8857, "C4H8O2"), ("ethanol", 702, "C2H6O"), ("cyclohexane", 8078, "C6H12"),
            ("2-propanol", 3776, "C3H8O"), ("toluene", 1140, "C7H8")]
WEIGHT = {"H": 1.008, "C": 12.011, "O": 15.999, "Cl": 35.45}          # the atomic weights of elements.yaml
COLUMNS = ["name", "cid", "formula", "molar_mass_g_mol", "boiling_C", "flash_C", "ignition_card_C", "ignition_hsdb_C",
           "vapour_pressure_kPa", "vapour_pressure_at_C", "density_g_mL", "density_at_C", "heat_of_vaporization_kJ_mol",
           "heat_of_vaporization_at_C"]
CARD, HSDB, PAC = "ILO-WHO International Chemical Safety Cards", "Hazardous Substances Data Bank", "PAC Chemical Database"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def values(record, heading, source):
    """All lines of one source under one heading."""
    names = {r["ReferenceNumber"]: r["SourceName"] for r in record["Reference"]}

    def walk(section):
        if section.get("TOCHeading") == heading:
            for item in section.get("Information", []):
                if names[item["ReferenceNumber"]].startswith(source):
                    for line in item["Value"].get("StringWithMarkup", []):
                        yield line["String"]
        for inner in section.get("Section", []):
            yield from walk(inner)
    return [line for part in record["Section"] for line in walk(part)]


def first(lines, pattern):
    for line in lines:
        hit = re.search(pattern, line)
        if hit:
            return hit
    return None


def molar_mass(formula):
    return sum(WEIGHT[e] * int(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula))


def row(name, cid, formula, record):
    out = dict.fromkeys(COLUMNS, "")
    out.update(name=name, cid=str(cid), formula=formula, molar_mass_g_mol=f"{molar_mass(formula):.2f}")
    out["boiling_C"] = first(values(record, "Boiling Point", CARD), r"^(-?[\d.]+) *°C")[1]
    flash = first(values(record, "Flash Point", CARD), r"^(-?[\d.]+) *°C c\.c\.")
    out["flash_C"] = flash[1] if flash else ""
    out["ignition_card_C"] = first(values(record, "Autoignition Temperature", CARD), r"^([\d-]+) *°C")[1]
    fire = first(values(record, "Autoignition Temperature", HSDB), r"(\d+) *°C")
    out["ignition_hsdb_C"] = fire[1] if fire else ""
    p = first(values(record, "Vapor Pressure", CARD), r"kPa at (\d+) *°C: ([\d.]+)")
    out["vapour_pressure_at_C"], out["vapour_pressure_kPa"] = p[1], p[2]
    d = first(values(record, "Density", PAC), r"^([\d.]+) *@ *(\d+) *°C")
    out["density_g_mL"], out["density_at_C"] = d[1], d[2]
    heat = values(record, "Heat of Vaporization", HSDB)
    joule = first(heat, r"([\d.]+) *[kK]J/mole? *\(?at (25) *°C")
    if joule:
        out["heat_of_vaporization_kJ_mol"], out["heat_of_vaporization_at_C"] = joule[1], joule[2]
    else:                                                      # diethyl ether: in calories for one gram
        cal = first(heat, r"([\d.]+) cal/g at (\d+) *°C")
        out["heat_of_vaporization_kJ_mol"] = f"{float(cal[1]) * 4.184 * float(out['molar_mass_g_mol']) / 1000:.2f}"
        out["heat_of_vaporization_at_C"] = cal[2]
    return out


def text_of(rows):
    out = io.StringIO()
    w = csv.DictWriter(out, COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


def rows():
    with open(TABLE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lowest(r):
    """The lowest temperature at which one of the two sources lets the vapour catch fire by itself."""
    return min(int(x) for x in re.split("-", r["ignition_card_C"]) + [r["ignition_hsdb_C"]] if x)


def check(table):
    """The counts of the lab lab:bat-ten-solvents."""
    if [(r["name"], int(r["cid"]), r["formula"]) for r in table] != SOLVENTS:
        fault("the ten names")
    boiling = [int(r["boiling_C"]) for r in table]
    if boiling != sorted(boiling) or (boiling[0], boiling[-1]) != (35, 111):
        fault("the boiling points")
    if [r["name"] for r in table if not r["flash_C"]] != ["dichloromethane"]:
        fault("the empty flash points")
    for plate, over_flash, over_fire in ((200, 9, 1), (350, 9, 3), (550, 9, 9)):
        got = sum(bool(r["flash_C"]) and float(r["flash_C"]) < plate for r in table), sum(lowest(r) < plate for r in table)
        if got != (over_flash, over_fire):
            fault(f"a plate at {plate} °C: {got}")
    print(f"{len(table)} solvents, {sum(bool(r['flash_C']) for r in table)} of them with a flash point")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    got = []
    for name, cid, formula in SOLVENTS:
        path = os.path.join(out, f"{cid}.json")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(cid), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as page:
                data = page.read()
            with open(path, "wb") as f:
                f.write(data)
            time.sleep(5)                                      # robots.txt of PubChem asks for it
        with open(path, encoding="utf-8") as f:
            got.append(row(name, cid, formula, json.load(f)["Record"]))
    return got


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        text = text_of(fetch(sys.argv[1]))
        if text != text_of(rows()):
            fault("PubChem has other values today than the table")
    check(rows())
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main()
