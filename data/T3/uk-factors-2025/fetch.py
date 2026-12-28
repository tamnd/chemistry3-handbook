#!/usr/bin/env python3
"""Climate factors of the government of the United Kingdom: make the two tables of extract/ and check the numbers of the book.

usage:
  python3 -I fetch.py DIR           download the four flat files to DIR and compare the tables with them
  python3 -I fetch.py --write DIR   the same, and write the tables
  python3 -I fetch.py --check       check the numbers of the book only, without the network

factors-2025.csv has rows of the edition of 2025, found by their ID. editions.csv has eight of them in four editions, found by their words. The lorry is not among them,
because the edition of 2026 counts cooled lorries in another row.
"""

import csv
import hashlib
import io
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as tree
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://assets.publishing.service.gov.uk/media/"
FILES = {2020: "5edfa176d3bf7f1eb2043f01/Conversion_Factors_2020_-_Flat_file__for_automatic_processing_only_.xlsx",
         2024: "6722567c10b0d582ee8c4953/ghg-conversion-factors-2024-FlatFormat_v1_1.xlsx",
         2025: "6846b6ea57f3515d9611f0dd/ghg-conversion-factors-2025-flat-format.xlsx",
         2026: "6a6c9748862aaf18d9c62ac9/ghg-conversion-factors-2026-flat-format-revised.xlsx"}
# ID in the edition of 2025: (our name, what is counted, unit). A factor for a tonne is printed for a kilogram.
ROWS = {
    "7_400_4000_5_1": ("electricity, power stations", "fuel burned in the power stations of the UK", "kWh"),
    "13_402_4000_5_1": ("electricity, lost on the grid", "what is lost between the station and the socket", "kWh"),
    "15_917_4000_5_1": ("electricity, making the fuel", "winning and bringing the fuel for the stations", "kWh"),
    "15_918_4000_5_1": ("electricity, making the fuel for the loss", "winning and bringing the fuel for what is lost on the grid", "kWh"),
    "1_100_1004_6_1": ("natural gas, burned", "burning, gross calorific value", "kWh"),
    "17_404_4005_1_1": ("tap water", "supply", "m3"),
    "18_405_4006_1_1": ("waste water", "treatment", "m3"),
    "27_304_3140_14_1": ("lorry", "all diesel lorries, average load, burning the fuel", "t km"),
    "27_303_3106_14_1": ("van", "average van, burning the fuel", "t km"),
    "27_315_3151_14_1": ("freight train", "", "t km"),
    "27_320_3235_14_1": ("container ship", "average", "t km"),
    "27_317_3156_14_1": ("freight plane, long way", "with the effects high in the air", "t km"),
    "4_301_3074_4_1": ("car", "average car, unknown fuel, burning the fuel", "km"),
    "3_200_2000_3_1": ("carbon dioxide", "climate factor of the gas", "kg"),
    "3_200_2003_3_1": ("methane", "climate factor of the gas", "kg"),
    "3_200_2006_3_1": ("nitrous oxide", "climate factor of the gas", "kg"),
    "3_200_2024_3_1": ("HFC-134a", "climate factor of the gas", "kg"),
    "19_501_5060_15_1": ("clothing, new", "from the raw material to the shop", "kg"),
    "19_501_5061_15_1": ("clothing, used again", "sorting and way", "kg"),
    "19_501_5056_15_1": ("glass, new", "from the raw material to the shop", "kg"),
    "19_501_5059_15_1": ("glass, from old glass", "from sorting to the shop", "kg"),
    "19_505_5120_15_1": ("plastics, average, new", "from the raw material to the shop", "kg"),
    "19_505_5123_15_1": ("plastics, average, from old plastics", "from sorting to the shop", "kg"),
    "19_505_5124_15_1": ("plastic film, new", "from the raw material to the shop", "kg"),
    "19_505_5128_15_1": ("stiff plastics, new", "from the raw material to the shop", "kg"),
    "19_505_5140_15_1": ("PET, new", "from the raw material to the shop", "kg"),
    "19_505_5143_15_1": ("PET, from old PET", "from sorting to the shop", "kg"),
    "19_506_5164_15_1": ("paper, new", "from the raw material to the shop", "kg"),
    "19_506_5167_15_1": ("paper, from old paper", "from sorting to the shop", "kg"),
    "19_506_5156_15_1": ("board, new", "from the raw material to the shop", "kg"),
    "19_506_5159_15_1": ("board, from old board", "from sorting to the shop", "kg"),
    "19_504_5116_15_1": ("steel cans, new", "from the raw material to the shop", "kg"),
    "19_504_5104_15_1": ("aluminium cans and foil, new", "from the raw material, without forming", "kg"),
    "19_504_5107_15_1": ("aluminium cans and foil, from old aluminium", "from sorting, without forming", "kg"),
    "20_501_5278_15_1": ("clothing, in a landfill", "way and landfill", "kg"),
    "20_501_5276_15_1": ("clothing, burned for energy", "the way to the plant only, the fire is not counted here", "kg"),
}
SAME = {  # our name: the words that stand in a row of every edition, and the unit
    "electricity, power stations": (("Electricity generated", "Electricity: UK"), "kWh"),
    "methane": (("Kyoto", "Methane"), "kg"), "HFC-134a": (("Kyoto", "HFC-134a"), "kg"),
    "clothing, new": (("Material use", "Clothing", "Primary material production"), "tonnes"), "glass, new": (("Material use", "Glass", "Primary material production"), "tonnes"),
    "plastics, average, new": (("Material use", "Plastics: average plastics", "Primary material production"), "tonnes"),
    "PET, new": (("Material use", "Plastics: PET (incl. forming)", "Primary material production"), "tonnes"),
    "paper, new": (("Material use", "Paper and board: paper", "Primary material production"), "tonnes")}
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(path):
    """All rows of the sheet with the factors, as lists of the filled cells."""
    with zipfile.ZipFile(path) as z:
        words = ["".join(t.text or "" for t in si.iter(NS + "t")) for si in tree.fromstring(z.read("xl/sharedStrings.xml"))]
        sheets = [s.get("name") for s in tree.fromstring(z.read("xl/workbook.xml")).iter(NS + "sheet")]
        names = sorted((n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml", n)), key=lambda n: int(re.findall(r"\d+", n)[-1]))
        for row in tree.fromstring(z.read(dict(zip(sheets, names))["Factors by Category"])).iter(NS + "row"):
            cells = [(words[int(c.find(NS + "v").text)] if c.get("t") == "s" else c.find(NS + "v").text) for c in row.iter(NS + "c") if c.find(NS + "v") is not None]
            if cells:
                yield cells


def digits(x):
    return f"{float(x):.5g}"


def table(head, lines):
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(head)
    w.writerows(lines)
    return text.getvalue()


def make(folder):
    book = {}
    for year, name in FILES.items():
        path = os.path.join(folder, f"uk-{year}.xlsx")
        if not os.path.exists(path):
            ask = urllib.request.Request(BASE + name, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
            with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            print(f"{hashlib.sha256(f.read()).hexdigest()}  uk-{year}.xlsx")
        book[year] = list(rows(path))
    found = {r[0]: r for r in book[2025]}
    lines = []
    for key, (name, counted, unit) in ROWS.items():
        r = found[key]
        if r[-2] != "kg CO2e":
            fault(f"{key} is not in kg CO2e")
        lines.append((key, name, counted, unit, digits(float(r[-1]) / (1000 if unit == "kg" and "tonnes" in r else 1)), " / ".join(t.strip() for t in r[2:-2])))
    first = table(("id", "name", "counted", "unit", "kg_co2e", "words_of_the_source"), lines)
    lines = []
    for name, (need, unit) in SAME.items():
        out = [name, "kg" if unit == "tonnes" else unit]
        for year in FILES:
            hits = {float(r[-1]) for r in book[year] if "kg CO2e" in r and re.fullmatch(r"[\d.E+-]+", r[-1]) and unit in r and not any("WTT" in t or "T&D" in t or "assets" in t for t in r)
                    and all(any(t.strip().startswith(w) if w == "Kyoto" else t.strip() == w for t in r) for w in need)}
            if len(hits) != 1:
                fault(f"{name} {year}: {hits}")
                hits = {0.0}
            out.append(digits(hits.pop() / (1000 if unit == "tonnes" else 1)))
        lines.append(out)
    return {"factors-2025.csv": first, "editions.csv": table(("name", "unit", *(f"edition_{y}" for y in FILES)), lines)}


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check():
    f = {r["name"]: float(r["kg_co2e"]) for r in read("factors-2025.csv")}
    e = {r["name"]: [float(r[f"edition_{y}"]) for y in FILES] for r in read("editions.csv")}
    if len(f) != 36:
        fault(f"{len(f)} rows")
    power = f["electricity, power stations"]
    shirt = [0.15 * f["clothing, new"], 7.5 * 0.12 * power, 7.5 * 0.5 * power, 0.15 * f["lorry"], 0.15 * f["clothing, in a landfill"]]
    week = [[m * e[k][y] for m, k in ((0.120, "plastics, average, new"), (0.300, "glass, new"), (0.200, "paper, new"))] for y in range(4)]
    socket = [power, f["electricity, lost on the grid"], f["electricity, making the fuel"], f["electricity, making the fuel for the loss"]]
    for what, got, want, n in (("shirt", shirt, (3.35, 0.16, 0.66, 0.015, 0.07), 0.006), ("sum of the shirt", [sum(shirt)], (4.26,), 0.006), ("week of 2025", week[2], (0.38, 0.42, 0.27), 0.006),
                               ("week of 2020", week[0], (0.37, 0.25, 0.18), 0.006), ("one kWh at the socket", [socket[0], sum(socket[:2]), sum(socket)], (0.177, 0.196, 0.245), 0.0006)):
        print(what, [round(x, 4) for x in got])
        if any(abs(a - b) > n for a, b in zip(got, want)):
            fault(what)
    for k, y in e.items():
        if abs(y[2] / f[k] - 1) > 1e-4:
            fault(f"{k} differs in the two tables")


def main(argv):
    if argv != ["--check"]:
        folder = [a for a in argv if a != "--write"]
        if len(folder) != 1:
            print(__doc__)
            return 2
        for name, text in make(folder[0]).items():
            path = os.path.join(HERE, "extract", name)
            if "--write" in argv:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
            with open(path, encoding="utf-8") as f:
                if f.read() != text:
                    fault(f"extract/{name} is not what the source gives")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
