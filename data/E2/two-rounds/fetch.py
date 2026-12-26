#!/usr/bin/env python3
"""PFOA in the public water of the United States, looked for twice: with a reporting limit of 20 ng/L in 2013 to 2016 and
with one of 4 ng/L from 2023 on. Two files of the U.S. Environmental Protection Agency.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the two archives into DIR (about 25 MB), compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule, work of the government of the
United States. Date of the first download: 2026-12-24. The second file is made again four times a year, so its numbers may change.
"""

import csv
import io
import os
import sys
import urllib.request
import zipfile

BASE = "https://www.epa.gov/system/files/other-files/"
FILES = {"first": ("2024-04/ucmr3-occurrence-data.zip", "UCMR3_All.txt"), "second": ("2023-08/ucmr5-occurrence-data.zip", "UCMR5_All.txt")}
LIMIT = {"first": 20.0, "second": 4.0}      # ng/L
WORKS = "NJ0712001"
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def results(folder, name):
    """Each result for PFOA as (water works, sampling point, water, date, value in ng/L or None below the limit)."""
    out = []
    archive, inside = FILES[name]
    with zipfile.ZipFile(os.path.join(folder, os.path.basename(archive))) as z:
        member = next(n for n in z.namelist() if n.endswith(inside))
        with z.open(member) as f:
            for r in csv.DictReader(io.TextIOWrapper(f, "latin-1"), delimiter="\t", quoting=csv.QUOTE_NONE):
                if r["Contaminant"] == "PFOA":
                    if abs(float(r["MRL"]) * 1000 - LIMIT[name]) > 1e-6:
                        fault(name + ": a result with another limit")
                    value = round(float(r["AnalyticalResultValue"]) * 1000, 3) if r["AnalyticalResultsSign"] == "=" else None
                    out.append((r["PWSID"], r["SamplePointID"], r["FacilityWaterType"], r["CollectionDate"], value))
    return out


def text(head, rows):
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return f.getvalue()


def tables(folder):
    got = {name: results(folder, name) for name in FILES}
    both = {r[0] for r in got["first"]} & {r[0] for r in got["second"]}
    out = {}
    works = {}
    for i, name in enumerate(FILES):
        count = {}
        for w, _, _, _, value in got[name]:
            if w in both:
                n = works.setdefault(w, [0, 0, 0.0, 0, 0, 0.0])
                n[3 * i] += 1
                if value is not None:
                    n[3 * i + 1] += 1
                    n[3 * i + 2] = max(n[3 * i + 2], value)
                    count[value] = count.get(value, 0) + 1
        out[name + "-round"] = text(["PFOA_ng_L", "results"], [("below " + format(LIMIT[name], "g"), sum(r[0] in both for r in got[name]) - sum(count.values()))]
                                    + [(format(v, "g"), count[v]) for v in sorted(count)])
    rows = sorted(tuple(n) for n in works.values())
    out["works"] = text(["first_results", "first_found", "first_highest_ng_L", "second_results", "second_found", "second_highest_ng_L"],
                        [(a, b, format(c, "g") if b else "", d, e, format(f, "g") if e else "") for a, b, c, d, e, f in rows])
    one = [r for r in got["second"] if r[0] == WORKS]
    points = {p: chr(65 + i) for i, p in enumerate(sorted({r[1] for r in one}))}
    rows = []
    for _, p, water, day, value in one:
        m, d, y = (int(t) for t in day.split("/"))
        rows.append((points[p], {"SW": "river", "GW": "wells"}[water], f"{y}-{m:02d}-{d:02d}", "below 4" if value is None else f"{value:.1f}"))
    out["thirty"] = text(["point", "water", "day", "PFOA_ng_L"], sorted(rows))
    return out


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def means(name):
    """Results, found, and the mean of all results with zero, with half the limit and with the limit for the values below it."""
    rows = read(name + "-round")
    below = int(rows[0]["results"])
    found = [(float(r["PFOA_ng_L"]), int(r["results"])) for r in rows[1:]]
    n, total = below + sum(k for _, k in found), sum(v * k for v, k in found)
    return n, n - below, [(total + below * share * LIMIT[name]) / n for share in (0, 0.5, 1)]


def check():
    """The two rounds, the mean in three ways, and the thirty results of one water works."""
    for name in FILES:
        n, found, (zero, half, full) = means(name)
        print(f"{name}: {n} results, {found} found ({100 * found / n:.2f} percent); mean {zero:.2f}, {half:.2f} or {full:.2f} ng/L")
    works = read("works")
    first = sum(r["first_found"] != "0" for r in works)
    second = sum(r["second_found"] != "0" for r in works)
    old = sum(float(r["second_highest_ng_L"] or 0) >= LIMIT["first"] for r in works)
    print(f"{len(works)} water works in both rounds: found in {first}, then in {second}; with the old limit it would be {old}")
    if len(works) != 4435 or not old < first < second:
        fault("the water works are not as they should be")
    rows = read("thirty")
    found = [float(r["PFOA_ng_L"]) for r in rows if not r["PFOA_ng_L"].startswith("below")]
    print(f"thirty: {len(rows)} results, {len(found)} found, sum {sum(found):.1f} ng/L")
    if len(rows) != 30 or len(found) != 16:
        fault("the list of thirty is not as it should be")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    for archive, _ in FILES.values():
        path = os.path.join(folder, os.path.basename(archive))
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + archive, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                while part := r.read(1 << 20):
                    f.write(part)
    for name, new in tables(folder).items():
        kept = os.path.join(HERE, "extract", name + ".csv")
        if write:
            with open(kept, "w", encoding="utf-8") as f:
                f.write(new)
        with open(kept, encoding="utf-8") as f:
            if f.read() != new:
                fault(name + ": the extract does not come from these files")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
