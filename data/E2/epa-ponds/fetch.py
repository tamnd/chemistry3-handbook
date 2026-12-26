#!/usr/bin/env python3
"""EPA long-term monitoring of acidified surface waters: two ponds in Maine, and 76 lakes with their pH and their buffer.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the files into DIR, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://doi.org/10.23719/1518546, version 1.3, public domain. Date of the first download: 2026-12-24.
"""

import csv
import datetime
import hashlib
import io
import os
import re
import sys
import urllib.request
import zipfile
from xml.etree import ElementTree

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://pasteur.epa.gov/uploads/10.23719/1518546/"
FILES = ["LTM_Data_2025_9_23.xlsx", "Site_Information_2025_9_23.xlsx"]
PONDS = {"1E1-134": "Mud Pond", "1E1-135": "Salmon Pond"}
COLUMNS = [("ph_open_to_air", "PH_EQ", 2), ("ph_closed", "PH_STVL", 2), ("anc_ueq_l", "ANC_UEQ_L", 1), ("ca_ueq_l", "CA_UEQ_L", 1),
           ("mg_ueq_l", "MG_UEQ_L", 1), ("na_ueq_l", "NA_UEQ_L", 1), ("k_ueq_l", "K_UEQ_L", 1), ("so4_ueq_l", "SO4_UEQ_L", 1),
           ("no3_ueq_l", "NO3_UEQ_L", 1), ("cl_ueq_l", "CL_UEQ_L", 1), ("al_dissolved_ug_l", "AL_TD", 0), ("doc_mg_l", "DOC_MG_L", 1)]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def sheet(path, number):
    """The rows of a sheet as lists of texts."""
    n = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(path) as z:
        words = []
        if "xl/sharedStrings.xml" in z.namelist():
            words = ["".join(t.text or "" for t in s.iter(n + "t")) for s in ElementTree.fromstring(z.read("xl/sharedStrings.xml"))]
        with z.open("xl/worksheets/sheet%d.xml" % number) as f:
            for _, row in ElementTree.iterparse(f):
                if row.tag != n + "row":
                    continue
                line = []
                for c in row.iter(n + "c"):
                    k = 0
                    for a in re.match("[A-Z]+", c.get("r")).group():
                        k = 26 * k + ord(a) - 64
                    line += [""] * (k - len(line))
                    v = c.find(n + "v")
                    if c.get("t") == "inlineStr":
                        line[k - 1] = "".join(t.text or "" for t in c.iter(n + "t"))
                    elif v is not None:
                        line[k - 1] = words[int(v.text)] if c.get("t") == "s" else v.text
                yield line
                row.clear()


def table(path, first):
    """The rows as dictionaries, from the sheet whose first heading is `first`."""
    with zipfile.ZipFile(path) as z:
        count = len([x for x in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml", x)])
    for number in range(1, count + 1):
        rows = sheet(path, number)
        head = next(rows, [])
        if head and head[0] == first:
            return [dict(zip(head, r + [""] * (len(head) - len(r)))) for r in rows]
    raise SystemExit("no sheet with " + first)


def number(text):
    try:
        return float(text)
    except ValueError:
        return None


def mean(rows, name):
    v = [number(r.get(name, "")) for r in rows]
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def day(text):
    if re.match(r"\d{4}-", text):
        return text[:10]
    return (datetime.date(1899, 12, 30) + datetime.timedelta(days=int(float(text)))).isoformat()


def show(value, digits):
    return "" if value is None else "%.*f" % (digits, value)


def make(folder):
    """The two extracts as texts."""
    sites = {r["SITE_ID"]: r for r in table(os.path.join(folder, FILES[1]), "SITE_ID")}
    rows = [r for r in table(os.path.join(folder, FILES[0]), "SITE_ID") if "ake" in r["WATERBODY_TYPE"]]
    for r in rows:
        r["day"] = day(r["DATE_SMP"])
    one = io.StringIO()
    w = csv.writer(one, lineterminator="\n")
    w.writerow(["pond", "date"] + [c[0] for c in COLUMNS])
    for site in sorted(PONDS):
        for r in sorted((r for r in rows if r["SITE_ID"] == site), key=lambda r: r["day"]):
            w.writerow([PONDS[site], r["day"]] + [show(number(r.get(c[1], "")), c[2]) for c in COLUMNS])
    two = io.StringIO()
    w = csv.writer(two, lineterminator="\n")
    w.writerow(["site", "name", "state", "samples_from_2015", "anc_ueq_l", "ph_open_to_air", "doc_mg_l"])
    late = {}
    for r in rows:
        if r["day"] >= "2015":
            late.setdefault(r["SITE_ID"], []).append(r)
    for site in sorted(late):
        a, p = mean(late[site], "ANC_UEQ_L"), mean(late[site], "PH_EQ")
        if a is not None and p is not None:
            w.writerow([site, sites[site]["SITE_NAME"], sites[site]["STATE"], len(late[site]), show(a, 1), show(p, 2),
                        show(mean(late[site], "DOC_MG_L"), 1)])
    return {"ponds.csv": one.getvalue(), "lakes.csv": two.getvalue()}


def check():
    with open(os.path.join(HERE, "extract", "ponds.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for pond, gap, anc in (("Mud Pond", -25.3, -24.9), ("Salmon Pond", 68.3, 51.3)):
        old = [r for r in rows if r["pond"] == pond and "1983" <= r["date"][:4] <= "1987"]
        plus = sum(mean(old, k) for k in ("ca_ueq_l", "mg_ueq_l", "na_ueq_l", "k_ueq_l"))
        minus = sum(mean(old, k) for k in ("so4_ueq_l", "no3_ueq_l", "cl_ueq_l"))
        if abs(plus - minus - gap) > 0.3 or abs(mean(old, "anc_ueq_l") - anc) > 0.1:
            fault("%s: gap %.1f, anc %.1f" % (pond, plus - minus, mean(old, "anc_ueq_l")))
    with open(os.path.join(HERE, "extract", "lakes.csv"), newline="", encoding="utf-8") as f:
        lakes = list(csv.DictReader(f))
    if len(lakes) != 76 or any(not 4 < float(r["ph_open_to_air"]) < 8.6 for r in lakes):
        fault("lakes: %d rows" % len(lakes))


def main(args):
    write = "--write" in args
    rest = [a for a in args if not a.startswith("--")]
    if rest:
        os.makedirs(rest[0], exist_ok=True)
        for name in FILES:
            path = os.path.join(rest[0], name)
            if not os.path.exists(path):
                ask = urllib.request.Request(BASE + name, headers={"User-Agent": "handbook-reader/1.0"})
                with urllib.request.urlopen(ask, timeout=120) as r, open(path, "wb") as f:
                    f.write(r.read())
            with open(path, "rb") as f:
                print(hashlib.sha256(f.read()).hexdigest() + "  " + name)
        for name, text in make(rest[0]).items():
            path = os.path.join(HERE, "extract", name)
            if write:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(text)
            elif open(path, encoding="utf-8", newline="").read() != text:
                fault(name + " differs from the source")
    check()
    print("%d faults" % len(faults))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
