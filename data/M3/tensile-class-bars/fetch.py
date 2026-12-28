#!/usr/bin/env python3
"""Eleven metal bars that a class pulled in 2025: the numbers of section 4.2 and of lab:tou-eleven-bars.

usage:
  python3 -I fetch.py            print the numbers of the chapter from extract/
  python3 -I fetch.py --check    the same, for the check of the data folders; no network
  python3 -I fetch.py FOLDER     get the archive of the source, put it there, and write extract/ again
"""

import csv
import hashlib
import io
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://zenodo.org/records/23424130/files/TensileTestProject.zip?download=1"
RAW = "TensileTestProject/data/dataClass2025/rawData/"
GAUGE = 50.0  # mm, from the names of the sheets
BARS = {
    "steel-1018-1": "1018_Crosshead", "steel-1018-2": "1018_2_", "steel-4130-1": "4130_Crosshead", "steel-4130-2": "4130_2_",
    "brass-1": "BRASS_", "brass-2": "Brass_2_", "brass-3": "Brass_3_", "copper-1": "COPPER_", "copper-2": "Crosshead_Copper_2_",
    "aluminium-1": "Crosshead_Aluminum_", "aluminium-2": "aluminum_2_",
}
CLASS = (("width_mm", "Width (mm)"), ("thickness_mm", "Thickness (mm)"), ("largest_load_n", "Maximum Force (N)"), ("class_modulus_mpa", "Modulus of Elasticity (N/mm²)"),
         ("class_yield_mpa", "Yield Strength (Offset = 0.2%) (N/mm²)"), ("marks_after_mm", "Final Marked Gage Length (mm)"), ("area_after_mm2", "Final Area (mm²)"))
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def sheets(data):
    """The two sheets of a workbook, each as a list of rows {column letter: text}."""
    z = zipfile.ZipFile(io.BytesIO(data))
    words = ["".join(t.text or "" for t in si.iter(NS + "t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    out = []
    for n in ("xl/worksheets/sheet1.xml", "xl/worksheets/sheet2.xml"):
        rows = []
        for r in ET.fromstring(z.read(n)).iter(NS + "row"):
            row = {}
            for c in r.iter(NS + "c"):
                v = c.find(NS + "v")
                if v is not None:
                    row[re.match("[A-Z]+", c.get("r")).group()] = words[int(v.text)] if c.get("t") == "s" else v.text
            rows.append(row)
        out.append(rows)
    return out


def readings(rows):
    """(seconds, load in N, way of the grips in mm, gauge in mm) of a sheet, up to the last reading before the bar was in two."""
    out = []
    for r in rows:
        try:
            out.append((float(r["E"]), float(r["B"]), float(r["C"]), float(r["D"])))
        except (KeyError, ValueError):
            continue
    top = max(range(len(out)), key=lambda i: out[i][1])
    end = next(i for i in range(top, len(out)) if out[i][1] < 0.5 * out[top][1])
    return out[:end - 2], top


def write(folder):
    path = os.path.join(folder, "TensileTestProject.zip")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "textbook-check/1.0"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        print("TensileTestProject.zip", hashlib.sha256(f.read()).hexdigest())
    z = zipfile.ZipFile(path)
    names = [n for n in z.namelist() if n.startswith(RAW) and n.endswith(".xlsx")]
    a = ["# One line for each bar, as the class wrote it down. The marks stood 50 mm apart before the test.", "bar," + ",".join(k for k, _ in CLASS)]
    b = ["# Load in newtons, way of the grips and reading of the gauge in millimetres. Every fifth reading up to a strain of 0.01, then every 25th, and the largest.",
         "bar,seconds,load_n,grips_mm,gauge_mm"]
    for bar, start in BARS.items():
        name, = [n for n in names if n[len(RAW):].startswith(start)]
        one, two = sheets(z.read(name))
        card = {one[0][k]: one[1].get(k) for k in one[0]}
        a.append(bar + "," + ",".join(f"{float(card[w]):.6g}" for _, w in CLASS))
        rows, top = readings(two)
        steep = next(i for i, r in enumerate(rows) if r[3] > 0.01 * GAUGE)
        keep = sorted({*range(0, steep, 5), *range(steep, len(rows), 25), top, len(rows) - 1})
        b += [f"{bar},{rows[i][0]:.2f},{rows[i][1]:.1f},{rows[i][2]:.4f},{rows[i][3]:.5f}" for i in keep]
        area = float(card["Width (mm)"]) * float(card["Thickness (mm)"])
        print(bar, "from all readings: ", *(f"{k} {v:.6g}" for k, v in evaluate([(g / GAUGE, n / area) for _, n, _, g in rows]).items()))
    for name, lines in (("bars.csv", a), ("curves.csv", b)):
        with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if x[0] != "#"))


def line(points):
    """The slope of the best straight line, and the strain at which it meets zero."""
    n = len(points)
    x, y = sum(e for e, _ in points) / n, sum(s for _, s in points) / n
    slope = sum((e - x) * (s - y) for e, s in points) / sum((e - x) ** 2 for e, _ in points)
    return slope, x - y / slope


def evaluate(c):
    """The numbers of one curve of (strain, stress in MPa): slopes in GPa over three ranges, yield, strength, areas in MJ/m3."""
    top = max(range(len(c)), key=lambda i: c[i][1])
    strength = c[top][1]
    steep = next(i for i, p in enumerate(c) if p[1] > 0.7 * strength)

    def between(a, b):
        return line([p for p in c[:steep] if a * strength < p[1] < b * strength])

    slope, zero = between(0.15, 0.45)
    out = {"modulus": slope / 1000, "low": between(0.02, 0.15)[0] / 1000, "high": between(0.30, 0.45)[0] / 1000}
    for (e, s), (f, t) in zip(c, c[1:]):
        a, b = s - slope * (e - zero - 0.002), t - slope * (f - zero - 0.002)
        if s > 0.2 * strength and b <= 0 < a:
            out["yield"] = s + (t - s) * a / (a - b)
            break
    out["strength"], out["at"] = strength, c[top][0]
    out["last"] = c[-1][0]
    out["work"] = sum((c[i][1] + c[i + 1][1]) / 2 * (c[i + 1][0] - c[i][0]) for i in range(len(c) - 1))
    out["spring"] = out["yield"] ** 2 / (2 * slope)
    return out


def curves():
    """For each bar the line of the class and the curve as (strain, stress in MPa) with the area at the start."""
    out = {}
    rows = table("curves.csv")
    for b in table("bars.csv"):
        area = float(b["width_mm"]) * float(b["thickness_mm"])
        out[b["bar"]] = (b, [(float(r["gauge_mm"]) / GAUGE, float(r["load_n"]) / area) for r in rows if r["bar"] == b["bar"]])
    return out


# modulus in GPa, yield and strength in MPa, elongation of the marks in percent, work in MJ/m3; from all readings, so the extract may differ by less than 1
PRINTED = {
    "steel-1018-1": (163, 390, 405, 12.6, 12), "steel-1018-2": (150, 378, 394, 13.8, 9), "steel-4130-1": (247, 337, 452, 34.5, 144), "steel-4130-2": (142, 364, 486, 32.0, 167),
    "brass-1": (104, 304, 386, 40.0, 151), "brass-2": (80, 254, 333, 37.8, 117), "brass-3": (93, 274, 363, 27.0, 79), "copper-1": (88, 197, 209, 21.1, 30), "copper-2": (78, 253, 260, 21.8, 42),
    "aluminium-1": (66, 274, 311, 18.2, 39), "aluminium-2": (65, 223, 261, 14.5, 52),
}


def checks():
    """The numbers that the chapter prints."""
    for bar, (b, c) in curves().items():
        v = evaluate(c)
        got = (v["modulus"], v["yield"], v["strength"], 2 * float(b["marks_after_mm"]) - 100, v["work"])
        assert all(abs(x - y) < 0.8 for x, y in zip(got, PRINTED[bar])), (bar, got)


def main():
    checks()
    for bar, (b, c) in curves().items():
        v = evaluate(c)
        print(f"{bar}: modulus {v['modulus']:.1f} GPa (class {float(b['class_modulus_mpa']) / 1000:.0f}), low {v['low']:.0f}, high {v['high']:.0f}, yield {v['yield']:.1f} (class {b['class_yield_mpa']}), "
              f"strength {v['strength']:.1f} at {100 * v['at']:.1f} %, last reading {100 * v['last']:.1f} %, marks {2 * float(b['marks_after_mm']) - 100:.1f} %, work {v['work']:.1f}, spring {v['spring']:.2f} MJ/m3")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        write(sys.argv[1])
    main()
