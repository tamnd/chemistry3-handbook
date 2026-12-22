#!/usr/bin/env python3
"""Hydrogen and oxygen isotopes in the rivers of the United States: get the file, make the two tables, and check them.

T. B. Coplen and C. Kendall, U.S. Geological Survey Open-File Report 00-160 (2000), file of 15 September 2014.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   download, and write extract/ again
"""

import csv
import datetime
import hashlib
import io
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "nbdata_updated.xlsx": "https://pubs.usgs.gov/of/2000/ofr00-160/nbdata_updated.xlsx",
}
FILE = "nbdata_updated.xlsx"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# oxygen and hydrogen of four samples that stand far from the others already in the file of the source
FAR = {(-1.31, -41.1), (8.46, 12.4), (-8.55, -101.8), (-7.45, -104.0)}


def cells(path):
    """The rows of the sheet "Data" as maps from the letter of the column to the text. The file is a zip archive of XML."""
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(path) as z:
        words = ["".join(t.text or "" for t in si.iter(ns + "t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        sheet = ET.fromstring(z.read("xl/worksheets/sheet2.xml"))
    for row in sheet.iter(ns + "row"):
        out = {}
        for c in row.findall(ns + "c"):
            v = c.find(ns + "v")
            if v is not None:
                out[c.get("r").rstrip("0123456789")] = words[int(v.text)] if c.get("t") == "s" else v.text
        yield out


def extract(path):
    """The two tables of extract/, as text."""
    rows = cells(path)
    head = next(rows)
    if [head.get(k) for k in "ABCD"] != ["Station_Code", "Collection_Date", "Delta_H-2", "Delta_O-18"]:
        fault("the first columns of the sheet have other names")
    number = lambda s, n: "nan" if s in (None, "") else f"{float(s):.{n}f}"
    stations, samples = {}, []
    for r in rows:
        if "A" not in r:
            continue
        code = r["A"].strip()
        stations[code] = [code, r["E"].strip(), r["F"].strip(), number(r.get("I"), 4), number(r.get("J"), 4), number(r.get("M"), 0)]
        day = r.get("B")
        day = (datetime.date(1899, 12, 30) + datetime.timedelta(days=int(float(day)))).isoformat() if day else "nan"
        samples.append([code, day, number(r.get("C"), 2), number(r.get("D"), 2)])
    out = {}
    for name, header, body in (("stations", "station,name,state,latitude,longitude,altitude_ft", sorted(stations.values())),
                               ("samples", "station,date,delta_2H_permil,delta_18O_permil", samples)):
        text = io.StringIO()
        w = csv.writer(text, lineterminator="\n")
        w.writerows([header.split(","), *body])
        out[name] = text.getvalue()
    return out


def check():
    stations, samples = table("stations"), table("samples")
    codes = {r["station"] for r in stations}
    if (len(stations), len(codes)) != (391, 391):
        fault(f"{len(stations)} stations and not 391")
    if len(samples) != 4795:
        fault(f"{len(samples)} samples and not 4795")
    if {r["station"] for r in samples} != codes:
        fault("a sample has no station, or a station has no sample")
    pairs = [(float(r["delta_18O_permil"]), float(r["delta_2H_permil"])) for r in samples]
    pairs = [(o, h) for o, h in pairs if o == o and h == h]
    # Rain and rivers lie near one line, d2H = 8 d18O + 10. A wrong cell stands far away from it.
    far = [(o, h) for o, h in pairs if abs(h - 8 * o - 10) > 40]
    if set(far) != FAR:
        fault(f"{len(far)} samples are far from the line of the rain: {far[:5]}")
    mo, mh = (sum(x) / len(pairs) for x in zip(*pairs))
    slope = sum((o - mo) * (h - mh) for o, h in pairs) / sum((o - mo) ** 2 for o, _ in pairs)
    h = [float(r["delta_2H_permil"]) for r in samples if r["delta_2H_permil"] != "nan"]
    print(f"{len(codes)} stations, {len(samples)} samples, {len(h)} with hydrogen, {len(pairs)} with both;"
          f" hydrogen {min(h)} to {max(h)} permil; slope of hydrogen against oxygen {slope:.2f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-22; compare the numbers by eye")


def main(args):
    if len(args) != 1 + (args[:1] == ["--write"]):
        print(__doc__)
        return 2
    if args[0] == "--write":
        fetch(args[1])
        for name, text in extract(os.path.join(args[1], FILE)).items():
            with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8") as f:
                f.write(text)
    elif args[0] != "--check":
        fetch(args[0])
        for name, text in extract(os.path.join(args[0], FILE)).items():
            with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
                if f.read() != text:
                    fault(f"extract/{name}.csv is not what the file gives")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
