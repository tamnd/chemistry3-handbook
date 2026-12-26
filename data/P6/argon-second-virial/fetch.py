#!/usr/bin/env python3
"""The second virial coefficient of argon and of nine other gases, from volumes of the NIST Chemistry WebBook at low pressure.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the tables of the page into FOLDER, and compare them with extract/ as well
  python fetch.py --write FOLDER   write extract/ again from the tables in FOLDER
"""

import csv
import io
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/fluid.cgi"
ASK = {"Action": "Data", "Wide": "on", "Digits": "12", "RefState": "DEF", "TUnit": "K", "PUnit": "bar", "DUnit": "mol/l",
       "HUnit": "kJ/mol", "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
# Each equation of the page brings its own gas constant, from the year when it was fitted: 1986, 2014 and an older one. The constant of
# today would shift B by up to 3 cm3/mol. So the program finds from the volumes which one the page has used. In cm3 bar/(mol K).
CONSTANTS = (83.1451, 83.144598, 83.1434)
ARGON = "C7440371"
NINE = (100, 150, 200, 273.15, 300, 400, 500, 600, 700)    # K, the temperatures of the text
MORE = (90, 110, 125, 175, 250, 350, 450, 550, 650)        # K, for curves and for a test
# gas: the number of the page, the critical temperature in K and pressure in bar, the first and the last temperature, the step
GASES = {"He": ("C7440597", 5.1953, 2.2832, 4, 100, 4), "Ne": ("C7440019", 44.4, 26.6163, 30, 690, 20),
         "Kr": ("C7439909", 209.48, 55.25, 130, 750, 20), "Xe": ("C7440633", 289.733, 58.42, 180, 740, 20),
         "N2": ("C7727379", 126.192, 33.958, 80, 1080, 20), "O2": ("C7782447", 154.581, 50.43, 100, 1000, 20),
         "CO": ("C630080", 132.86, 34.94, 90, 490, 20), "CH4": ("C74828", 190.564, 45.992, 120, 620, 20),
         "C2H4": ("C74851", 282.35, 50.418, 180, 440, 20)}
DENSE = 300                                                # K, argon up to 1000 bar
faults = []


def questions():
    """The name and the question of each table of the page."""
    for t in NINE + MORE:
        yield f"Ar-{t:g}K", {"ID": ARGON, "Type": "IsoTherm", "T": f"{t:g}", "PLow": "0.1", "PHigh": "0.5", "PInc": "0.1"}
    yield "Ar-dense", {"ID": ARGON, "Type": "IsoTherm", "T": f"{DENSE}", "PLow": "0", "PHigh": "1000", "PInc": "20"}
    yield "Ar-200K-10bar", {"ID": ARGON, "Type": "IsoTherm", "T": "200", "PLow": "10", "PHigh": "10", "PInc": "1"}
    yield "Ar-150K-1bar", {"ID": ARGON, "Type": "IsoTherm", "T": "150", "PLow": "1", "PHigh": "1", "PInc": "1"}
    yield "Ne-150K-1bar", {"ID": GASES["Ne"][0], "Type": "IsoTherm", "T": "150", "PLow": "1", "PHigh": "1", "PInc": "1"}
    for g, (number, _, _, low, high, step) in GASES.items():
        for p in ("0.2", "0.4"):
            yield f"{g}-{p}bar", {"ID": number, "Type": "IsoBar", "P": p, "TLow": str(low), "THigh": str(high), "TInc": str(step)}


def rows(folder, name):
    with open(os.path.join(folder, name + ".tsv"), encoding="utf-8") as f:
        return [r for r in csv.DictReader(f, delimiter="\t") if r["Volume (l/mol)"] != "infinite"]


def excess(row, constant):
    """The volume of one mole minus RT/p, in cm3."""
    return 1000 * float(row["Volume (l/mol)"]) - constant * float(row["Temperature (K)"]) / float(row["Pressure (bar)"])


def constant_of(one, two):
    """The gas constant that the page has used, from the same hot gas at the pressure p and at 2p."""
    t = float(one["Temperature (K)"])
    y = [1000 * float(r["Volume (l/mol)"]) * float(r["Pressure (bar)"]) for r in (one, two)]
    found = (2 * y[0] - y[1]) / t
    near = min(CONSTANTS, key=lambda c: abs(c - found))
    if abs(near - found) > 0.00001:
        fault(f"no known gas constant is near {found:.6f}")
    return near


def at_zero(points):
    """The value at p = 0 of a straight line through the points (p, y), by least squares."""
    n = len(points)
    mp, my = sum(p for p, _ in points) / n, sum(y for _, y in points) / n
    slope = sum((p - mp) * (y - my) for p, y in points) / sum((p - mp) ** 2 for p, _ in points)
    return my - slope * mp


def read_all(folder):
    """The files of extract/ as text, made from the tables of the page."""
    argon, gases, dense, single = [], [], [], []
    hot = rows(folder, "Ar-700K")
    c = constant_of(hot[0], hot[1])
    for t in sorted(NINE + MORE):
        points = {float(r["Pressure (bar)"]): excess(r, c) for r in rows(folder, f"Ar-{t:g}K")}
        argon.append((f"{t:g}", f"{at_zero(list(points.items())):.2f}", "yes" if t in NINE else "no"))
    for g, (_, tc, pc, *_) in GASES.items():
        two = [{r["Temperature (K)"]: r for r in rows(folder, f"{g}-{p}bar") if "vapor" in r["Phase"] or "super" in r["Phase"]}
               for p in ("0.2", "0.4")]
        last = max(two[0], key=float)
        c = constant_of(two[0][last], two[1][last])
        a, b = ({t: excess(r, c) for t, r in x.items()} for x in two)
        for t in a:
            if t in b:
                gases.append((g, f"{float(t):g}", f"{2 * a[t] - b[t]:.2f}", f"{tc:g}", f"{pc:g}"))
    for r in rows(folder, "Ar-dense"):
        line = (f"{float(r['Pressure (bar)']):g}", f"{1000 * float(r['Volume (l/mol)']):.3f}")
        if line not in dense:                              # the page gives the row at 60 bar three times
            dense.append(line)
    for name, gas in (("Ar-150K-1bar", "Ar"), ("Ne-150K-1bar", "Ne"), ("Ar-200K-10bar", "Ar")):
        r = rows(folder, name)[0]
        single.append((gas, f"{float(r['Temperature (K)']):g}", f"{float(r['Pressure (bar)']):g}", f"{1000 * float(r['Volume (l/mol)']):.2f}"))
    out = {}
    for name, head, data in (("argon", ("T_K", "B_cm3_mol", "in_the_table_of_nine"), argon),
                             ("gases", ("gas", "T_K", "B_cm3_mol", "critical_T_K", "critical_p_bar"), gases),
                             ("argon-300K", ("p_bar", "V_cm3_mol"), dense), ("single", ("gas", "T_K", "p_bar", "V_cm3_mol"), single)):
        f = io.StringIO()
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(data)
        out[name + ".csv"] = f.getvalue()
    return out


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    for name, ask in questions():
        path = os.path.join(folder, name + ".tsv")
        if os.path.exists(path):
            continue
        request = urllib.request.Request(URL + "?" + urllib.parse.urlencode(ASK | ask), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r:
            data = r.read()
        with open(path, "wb") as f:
            f.write(data)
        time.sleep(6)                       # the robots file of the site asks for five seconds


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    argon = [(float(r["T_K"]), float(r["B_cm3_mol"])) for r in table("argon")]
    if len([r for r in table("argon") if r["in_the_table_of_nine"] == "yes"]) != 9:
        fault("the table of the text does not have nine values")
    lines = {"Ar": argon}
    for r in table("gases"):
        lines.setdefault(r["gas"], []).append((float(r["T_K"]), float(r["B_cm3_mol"])))
    for g, points in lines.items():
        top = max(points, key=lambda q: q[1])[0]           # B of helium and neon falls again when the gas is very hot
        cold = [b for t, b in points if t <= top]
        if any(b <= a for a, b in zip(cold, cold[1:])):
            fault(f"{g}: B does not grow with the temperature")
        if points[0][1] >= 0:
            fault(f"{g}: B of the coldest gas is not negative")
    dense = [(float(r["p_bar"]), float(r["V_cm3_mol"])) for r in table("argon-300K")]
    if any(b[1] >= a[1] for a, b in zip(dense, dense[1:])):
        fault("argon at 300 K: the volume does not fall as the pressure grows")
    first = min(dense)                                     # B from the lowest pressure of the other table, within the third term
    b = first[1] - CONSTANTS[0] * DENSE / first[0]
    if abs(b - dict(argon)[300]) > 1.5:
        fault(f"argon at 300 K: V - RT/p is {b:.1f} at {first[0]:g} bar and B is {dict(argon)[300]}")
    print(f"{len(argon)} values of B for argon, {sum(len(v) for g, v in lines.items() if g != 'Ar')} for {len(lines) - 1} other gases, "
          f"{len(dense)} volumes of argon at 300 K")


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
