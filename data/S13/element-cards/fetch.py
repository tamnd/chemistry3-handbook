#!/usr/bin/env python3
"""The element cards of S13: radius, density, melting point and boiling point of 55 elements, from seven sources.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py --cards     write extract/cards.csv again from the typed tables
  python fetch.py FOLDER      get the five reports (95 MB) into FOLDER, and check them and the numbers
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LEGACY = "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/"
URLS = {
    "report.pdf": "https://pubs.usgs.gov/bul/2131/report.pdf",
    "nbscircular500.pdf": LEGACY + "nbscircular500.pdf",
    "nbscircular539v2.pdf": LEGACY + "nbscircular539v2.pdf",
    "nbscircular539v3.pdf": LEGACY + "nbscircular539v3.pdf",
    "NIST.TN.2273.pdf": "https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2273.pdf",
}
TABLES = ("robie-1995", "radii", "others")
Z = {s: z for z, s in enumerate(
    "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr".split(), 1)}
Z.update({s: z for z, s in enumerate("Ag Cd In Sn Sb Te I Xe Cs Ba".split(), 47)})
Z.update({s: z for z, s in enumerate("Au Hg Tl Pb Bi".split(), 79)})
Z.update({"Rn": 86, "Fr": 87})
MOLAR = 8.31446261815324 * 273.15 / 101325 * 1000     # litres of an ideal gas at 0 degrees Celsius and 1 atmosphere
NOBLE = {"He": 4.0026, "Ne": 20.180, "Ar": 39.95, "Kr": 83.798, "Xe": 131.29, "Rn": 222}     # standard atomic weights; Rn-222
NOT_BOILING = {"As", "Se", "Te"}       # the point of the report is not that of a liquid that boils to the usual gas
EMPTY = {"density": {"Fr"}, "melting": {"He", "C", "As", "Sc", "Tl"}}     # places that stay empty, besides the gases
FIELDS = ["Z", "symbol", "radius_pm", "density_g_per_cm3", "gas_density_g_per_L", "form",
          "density_source", "melting_K", "melting_source", "boiling_K", "boiling_source"]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def digits(x, n):
    """x with n digits that count, without an exponent."""
    whole = len(str(int(x))) if x >= 1 else 0
    return f"{x:.{max(0, n - whole)}f}"


def cards():
    robie = {r["symbol"]: r for r in table("extract", "robie-1995")}
    radius = {r["symbol"]: r["radius_pm"] for r in table("extract", "radii")}
    other = {(r["symbol"], r["quantity"]): r for r in table("extract", "others")}
    out = []
    for s, z in Z.items():
        card = dict.fromkeys(FIELDS, "")
        card.update({"Z": str(z), "symbol": s, "radius_pm": radius[s]})
        r = robie.get(s)
        if r:
            card["form"] = r["form"]
        if s in NOBLE or r and r["form"].startswith("gas"):
            card["form"] = card["form"] or "gas " + s
            card["gas_density_g_per_L"] = digits((NOBLE[s] if s in NOBLE else float(r["weight_g"])) / MOLAR, 4)
            card["density_source"] = "computed"
        elif (s, "density") in other:
            card["density_g_per_cm3"], card["density_source"] = other[s, "density"]["value"], other[s, "density"]["source"]
        elif r:
            n = min(4, len(r["volume_cm3"].replace(".", "")))
            card["density_g_per_cm3"] = digits(float(r["weight_g"]) / float(r["volume_cm3"]), n)
            card["density_source"] = "robie1995"
        for q in ("melting", "boiling"):
            if (s, q) in other:
                card[q + "_K"], card[q + "_source"] = other[s, q]["value"], other[s, q]["source"]
            elif r and r[q + "_K"] and not (q == "boiling" and s in NOT_BOILING):
                card[q + "_K"], card[q + "_source"] = r[q + "_K"], "robie1995"
        out.append(card)
    text = io.StringIO()
    w = csv.DictWriter(text, FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
    return out, text.getvalue()


def check():
    for name in TABLES:
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings differ")
    out, text = cards()
    with open(os.path.join(HERE, "extract", "cards.csv"), encoding="utf-8", newline="") as f:
        if f.read() != text:
            fault("cards.csv is not what the typed tables give; run --cards")
    card = {c["symbol"]: c for c in out}
    for q in ("density", "melting"):
        key = {"density": "density_source", "melting": "melting_K"}[q]
        if {s for s, c in card.items() if not c[key]} != EMPTY[q]:
            fault(f"{q}: the empty places are {sorted(s for s, c in card.items() if not c[key])}")
    for s, c in card.items():
        if c["melting_K"] and c["boiling_K"] and float(c["boiling_K"]) <= float(c["melting_K"]):
            fault(f"{s}: boils below its melting point")
        if c["density_g_per_cm3"] and not 0.5 < float(c["density_g_per_cm3"]) < 20:
            fault(f"{s}: density {c['density_g_per_cm3']}")
    # two sources for one point: Robie and Hemingway beside the review of 2024, and beside Circular 500
    robie = {r["symbol"]: r for r in table("extract", "robie-1995")}
    for s in ("Li", "Na", "K", "Cs"):
        off = float(robie[s]["melting_K"]) - float(card[s]["melting_K"])
        if abs(off) > 0.5:
            fault(f"{s}: the two melting points differ by {off:.2f} K")
    print(f"{len(out)} cards; {sum(1 for c in out if c['melting_K'])} melting points, "
          f"{sum(1 for c in out if c['boiling_K'])} boiling points; the typings are the same")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in URLS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set; compare the pages by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] == "--cards":
        with open(os.path.join(HERE, "extract", "cards.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(cards()[1])
    elif args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
