#!/usr/bin/env python3
"""The tap water of the town of Rennes in France in the year 2025, from the official control of drinking water.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the results into DIR, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: the service "Qualité de l'eau potable" of Hub'Eau, https://hubeau.eaufrance.fr/page/api-qualite-eau-potable, with the
results of the health offices of France. Licence: Licence Ouverte (Etalab). Date of the first download: 2026-12-24.
"""

import csv
import io
import json
import os
import statistics
import sys
import urllib.parse
import urllib.request

TOWN, YEAR = "35238", "2025"
ASK = "https://hubeau.eaufrance.fr/api/v1/qualite_eau_potable/resultats_dis?"
NAME = f"{TOWN}-{YEAR}.json"
HERE = os.path.dirname(os.path.abspath(__file__))
# the code of the source, our name, the unit
PARAMETERS = [
    ("1449", "E. coli", "in 100 mL"), ("6455", "enterococci", "in 100 mL"), ("1447", "coliform bacteria", "in 100 mL"),
    ("1302", "pH", ""), ("1398", "free chlorine", "mg/L"), ("1399", "total chlorine", "mg/L"), ("1301", "temperature", "degrees C"),
    ("1303", "conductivity at 25 degrees C", "uS/cm"), ("1295", "turbidity", "NFU"), ("1340", "nitrate", "mg/L"),
    ("1327", "hydrogencarbonate", "mg/L"), ("1337", "chloride", "mg/L"), ("1338", "sulfate", "mg/L"), ("1374", "calcium", "mg/L"),
    ("1372", "magnesium", "mg/L"), ("1375", "sodium", "mg/L"), ("1367", "potassium", "mg/L"), ("7073", "fluoride", "mg/L"),
    ("1841", "organic carbon", "mg/L"), ("1370", "aluminium", "ug/L"), ("1393", "iron", "ug/L"), ("1369", "arsenic", "ug/L"),
    ("2036", "four trihalomethanes", "ug/L"), ("1751", "bromate", "ug/L"), ("6276", "pesticides, sum", "ug/L"),
]
SAMPLE = [("E_coli_in_100_mL", "1449"), ("free_chlorine_mg_per_L", "1398"), ("pH", "1302"), ("nitrate_mg_per_L", "1340"), ("turbidity_NFU", "1295")]
HALO = [("trichloromethane", "1135"), ("bromodichloromethane", "1167"), ("dibromochloromethane", "1158"), ("tribromomethane", "1122"), ("sum_of_four", "2036")]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def text(rows):
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows(rows)
    return f.getvalue()


def build(results):
    """The three tables of the extract from the list of all results."""
    by_code, by_sample, day = {}, {}, {}
    for r in results:
        by_code.setdefault(r["code_parametre"], []).append(r)
        # pH has two results in one sample, one from the place and one from the laboratory: the first one in the order of the source
        by_sample.setdefault(r["code_prelevement"], {}).setdefault(r["code_parametre"], r["resultat_numerique"])
        day[r["code_prelevement"]] = r["date_prelevement"][:10]
    numbers = [["parameter", "unit", "results", "lowest", "median", "highest", "above_zero", "limit", "reference"]]
    for code, name, unit in PARAMETERS:
        rows = [r for r in by_code[code] if r["resultat_numerique"] is not None]
        v = [r["resultat_numerique"] for r in rows]
        # in the works another limit holds than at the tap: the one that most results have
        most = lambda key: statistics.mode([r[key] or "" for r in rows]).replace(",", ".")
        numbers.append([name, unit, len(v), *(f"{x:g}" for x in (min(v), round(statistics.median(v), 4), max(v))), sum(x > 0 for x in v),
                        most("limite_qualite_parametre"), most("reference_qualite_parametre")])
    order = sorted(by_sample, key=lambda s: (day[s], s))
    show = lambda x: "" if x is None else f"{x:g}"
    samples = [["date", *(n for n, _ in SAMPLE)]] + [[day[s], *(show(by_sample[s].get(c)) for _, c in SAMPLE)] for s in order]
    halo = [["date", *(n + "_ug_per_L" for n, _ in HALO)]] + [[day[s], *(show(by_sample[s][c]) for _, c in HALO)] for s in order if "2036" in by_sample[s]]
    return {"numbers.csv": text(numbers), "samples.csv": text(samples), "trihalomethanes.csv": text(halo)}


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    n = {r["parameter"]: r for r in read("numbers.csv")}
    s = read("samples.csv")
    if len(s) != 285:
        fault(f"{len(s)} samples and not 285")
    nitrate = [float(r["nitrate_mg_per_L"]) for r in s if r["nitrate_mg_per_L"]]
    if len(nitrate) != int(n["nitrate"]["results"]) or max(nitrate) != float(n["nitrate"]["highest"]) or max(nitrate) > 50:
        fault("the nitrate of the samples does not agree with the table of the numbers")
    if any(float(r["E_coli_in_100_mL"] or 0) for r in s):
        fault("a sample has E. coli")
    for r in read("trihalomethanes.csv"):
        parts, total = sum(float(v) for k, v in r.items() if k not in ("date", "sum_of_four_ug_per_L")), float(r["sum_of_four_ug_per_L"])
        if abs(parts - total) > 0.15:
            fault(f"{r['date']}: the four molecules give {parts:g}, and the printed sum is {total:g}")
    # charges, in mmol/L, from the medians: mass in mg/L, molar mass in g/mol, charge
    ions = {"calcium": (40.08, 2), "magnesium": (24.31, 2), "sodium": (22.99, 1), "potassium": (39.10, 1),
            "hydrogencarbonate": (61.02, -1), "chloride": (35.45, -1), "sulfate": (96.06, -2), "nitrate": (62.00, -1)}
    c = {k: float(n[k]["median"]) / m * z for k, (m, z) in ions.items()}
    plus, minus = sum(v for v in c.values() if v > 0), -sum(v for v in c.values() if v < 0)
    print(f"positive charges {plus:.2f} mmol/L, negative charges {minus:.2f} mmol/L")
    if abs(plus - minus) > 0.05 * plus:
        fault("the charges of the median water do not balance within 5 percent")
    print(f"{len(s)} samples, nitrate median {statistics.median(nitrate):g} and highest {max(nitrate):g} mg/L")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        results = []
        url = ASK + urllib.parse.urlencode({"code_commune": TOWN, "date_min_prelevement": YEAR + "-01-01", "date_max_prelevement": YEAR + "-12-31", "size": 20000})
        while url:
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=100) as r:
                page = json.load(r)
            results += page["data"]
            url = (page.get("next") or "").replace("http:", "https:")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(results, f)
    with open(path, encoding="utf-8") as f:
        tables = build(json.load(f))
    for name, new in tables.items():
        target = os.path.join(HERE, "extract", name)
        if write:
            with open(target, "w", encoding="utf-8") as f:
                f.write(new)
        with open(target, encoding="utf-8") as f:
            if f.read() != new:
                fault(f"{name} does not come from these results. The service may have new or mended results since 2026-12-24")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    print("faults: " + str(len(faults)))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
