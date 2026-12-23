#!/usr/bin/env python3
"""Real gases from the NIST Chemistry WebBook: volumes at chosen temperatures and pressures, boiling and critical points.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the tables of the page into FOLDER, and compare them with extract/ as well
  python fetch.py --write FOLDER   write extract/ again from the tables in FOLDER
"""

import csv
import io
import math
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/fluid.cgi"
ASK = {"Wide": "on", "Digits": "7", "RefState": "DEF", "TUnit": "K", "PUnit": "bar", "DUnit": "mol/l", "HUnit": "kJ/mol",
       "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
IDS = {"He": "C7440597", "H2": "C1333740", "N2": "C7727379", "O2": "C7782447", "Ar": "C7440371", "CH4": "C74828",
       "CO2": "C124389", "NH3": "C7664417", "H2O": "C7732185"}
R = 0.08314462618                       # L bar/(mol K)
ATM = 1.01325                           # bar
ANDREWS = (286.25, 294.65, 304.25, 305.65, 308.65, 321.25)     # 13.1, 21.5, 31.1, 32.5, 35.5 and 48.1 °C
CRITICAL = {"He": (5.1953, 2.2832), "H2": (33.145, 12.964), "N2": (126.192, 33.958), "Ar": (150.687, 48.63),
            "CH4": (190.564, 45.992), "CO2": (304.1282, 73.773), "NH3": (405.56, 113.63), "H2O": (647.096, 220.64)}
REDUCED = ("N2", "Ar", "CH4", "CO2", "NH3", "H2O")
faults = []


def isotherm(gas, t, low, high, step):
    return f"{gas}-{t:g}K-{high:g}bar", gas, {"Type": "IsoTherm", "T": f"{t:g}", "PLow": f"{low:g}", "PHigh": f"{high:g}", "PInc": f"{step:g}"}


def questions():
    """The name, the gas and the question of each table of the page."""
    out = [isotherm("CO2", t, 5, 115, 2.5) for t in ANDREWS]
    out += [isotherm("CO2", 273.15, ATM, ATM, 1), isotherm("CO2", 320, 0, 100, 5)]
    out += [isotherm(g, 298.15, 0, 1000, 20) for g in ("He", "H2", "N2", "CH4", "CO2")]
    out += [isotherm(g, 723.15, 0, 1000, 25) for g in ("H2", "N2", "CO2", "NH3")]
    out += [isotherm(g, 284.01, 40, 60, 5) for g in ("N2", "O2")]
    out += [isotherm("N2", t, 20, 400, 20) for t in (150, 175, 200, 225, 250, 275, 310)]
    for g in REDUCED:
        t, p = CRITICAL[g]
        out += [isotherm(g, round(x * t, 2), round(p / 5, 3), round(6 * p, 3), round(p / 5, 3)) for x in (1.1, 1.2, 1.5)]
    for g, low, high, step in (("He", 15, 500, 5), ("H2", 40, 900, 10), ("N2", 100, 1100, 20), ("CO2", 220, 1100, 20), ("NH3", 260, 720, 20)):
        out.append((f"{g}-1bar", g, {"Type": "IsoBar", "P": "1", "TLow": str(low), "THigh": str(high), "TInc": str(step)}))
    out.append(("CO2-boiling", "CO2", {"Type": "SatT", "TLow": "220", "THigh": "304", "TInc": "2"}))
    return out


def rows(folder, name):
    with open(os.path.join(folder, name + ".tsv"), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def read_all(folder):
    """The files of extract/ as text, made from the tables of the page."""
    iso, bar, boil = [], [], []
    for name, gas, ask in questions():
        found, seen = rows(folder, name), set()
        if ask["Type"] == "SatT":
            boil = [(r["Temperature (K)"], r["Pressure (bar)"], r["Volume (l, l/mol)"], r["Volume (v, l/mol)"]) for r in found]
            continue
        for r in found:
            t, p, v, state = r["Temperature (K)"], r["Pressure (bar)"], r["Volume (l/mol)"], r["Phase"]
            if v == "infinite" or (p, v) in seen:         # the page repeats some rows
                continue
            seen.add((p, v))
            if ask["Type"] == "IsoTherm":
                iso.append((gas, t, p, v, state))
            else:
                bar.append((gas, t, v, r["Joule-Thomson (K/bar)"], state))
    point = []
    for g in CRITICAL:
        line = [(float(r["Temperature (K)"]), float(r["Pressure (bar)"])) for r in rows(folder, g + "-line")]
        last = rows(folder, g + "-line")[-1]
        t = 0.7 * line[-1][0]
        i = max(1, sum(q[0] <= t for q in line))      # CO2 melts at 0.71 of its critical temperature: there the line goes on
        a, b = line[i - 1], line[i]
        share = (1 / t - 1 / a[0]) / (1 / b[0] - 1 / a[0])
        p = math.exp(math.log(a[1]) + share * math.log(b[1] / a[1]))
        point.append((g, last["Temperature (K)"], last["Pressure (bar)"], last["Volume (v, l/mol)"], f"{p:.4g}"))
    out = {}
    for name, head, data in (("isotherms", ("gas", "T_K", "p_bar", "V_L_mol", "state"), iso),
                             ("one-bar", ("gas", "T_K", "V_L_mol", "throttle_K_bar", "state"), bar),
                             ("co2-boiling", ("T_K", "p_bar", "V_liquid_L_mol", "V_vapour_L_mol"), boil),
                             ("critical", ("gas", "T_K", "p_bar", "V_L_mol", "p_at_0.7_bar"), point)):
        f = io.StringIO()
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(data)
        out[name + ".csv"] = f.getvalue()
    return out


def get(folder, name, ask):
    path = os.path.join(folder, name)
    if os.path.exists(path):
        return
    request = urllib.request.Request(URL + "?" + urllib.parse.urlencode(ASK | ask), headers={"User-Agent": "chemistry3-handbook-fetch"})
    with urllib.request.urlopen(request, timeout=120) as r:
        data = r.read()
    with open(path, "wb") as f:
        f.write(data)
    time.sleep(6)                       # the robots file of the site asks for five seconds


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    for name, gas, ask in questions():
        get(folder, name + ".tsv", {"Action": "Data", "ID": IDS[gas]} | ask)
    for gas in CRITICAL:
        t = CRITICAL[gas][0]
        get(folder, gas + "-line.tsv", {"Action": "Data", "ID": IDS[gas], "Type": "SatT", "TLow": f"{0.7 * t:.4f}", "THigh": f"{t:.4f}", "TInc": f"{0.05 * t:.4f}"})


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    iso, bar, boil, point = table("isotherms"), table("one-bar"), table("co2-boiling"), table("critical")
    lines = {}
    for r in iso:
        lines.setdefault((r["gas"], float(r["T_K"])), []).append((float(r["p_bar"]), float(r["V_L_mol"])))
    for key, points in lines.items():
        points.sort(key=lambda q: (q[0], -q[1]))
        if any(b[1] >= a[1] for a, b in zip(points, points[1:])):
            fault(f"{key}: the volume does not fall as the pressure grows")
    v0 = dict(lines["CO2", 273.15])[ATM]
    if round(v0, 2) != 22.26:
        fault(f"one mole of CO2 at 0 °C and 1 atm takes {v0} L")
    for g in point:
        z = float(g["p_bar"]) * float(g["V_L_mol"]) / (R * float(g["T_K"]))
        if not 0.22 < z < 0.32:
            fault(f"{g['gas']}: pV/RT at the critical point is {z:.3f}")
        if any(abs(float(g[k]) / v - 1) > 2e-3 for k, v in zip(("T_K", "p_bar"), CRITICAL[g["gas"]])):
            fault(f"{g['gas']}: the critical point of the page is not the one of the questions")
    p13 = [p for p, _ in lines["CO2", 286.25]]
    pair = sorted(p for p in set(p13) if p13.count(p) == 2)
    curve = [(float(r["T_K"]), math.log(float(r["p_bar"]))) for r in boil]
    a, b = max(q for q in curve if q[0] <= 286.25), min(q for q in curve if q[0] >= 286.25)
    line = a[1] + (1 / 286.25 - 1 / a[0]) / (1 / b[0] - 1 / a[0]) * (b[1] - a[1])
    if len(pair) != 1 or abs(math.exp(line) / pair[0] - 1) > 1e-3:
        fault(f"the boiling pressure at 13.1 °C is {pair} in one table and {math.exp(line):.2f} in the other")
    print(f"{len(iso)} volumes on {len(lines)} lines, {len(bar)} at 1 bar, {len(boil)} boiling points, {len(point)} critical points")
    print(f"CO2 at 13.1 °C boils at {pair[0]:.2f} bar; one mole at 0 °C and 1 atm takes {v0:.3f} L")


def main(args):
    if len(args) == 2 and args[0] == "--write":
        fetch(args[1])
        for name, text in read_all(args[1]).items():
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        check()
        return 1 if faults else 0
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
        for name, text in read_all(args[0]).items():
            with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
                if f.read() != text:
                    fault(f"{name} is not what the page gives now")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
