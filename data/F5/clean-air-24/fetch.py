"""Fetch the three papers of the data set clean-air-24 and check the numbers.

usage:
  python3 -I fetch.py DIR       download the papers to DIR, compare the sums, find each number on its page, then check the list
  python3 -I fetch.py --check   check the list only, without the network

To find the numbers the program needs `pdftotext`. Date of the first download: 2026-12-24.

The checks:
  * each constant in steps.txt is the one of sources.csv, in the same order;
  * four constants follow from the table and the pressure: 298 K, 1 bar, 78 percent nitrogen, 21 percent oxygen;
  * each step has the same atoms on both sides.
"""

import csv
import hashlib
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPERS = {                                         # file, address, the number of the page before the first one
    "saunders2003": ("acp-3-161-2003.pdf", "https://acp.copernicus.org/articles/3/161/2003/acp-3-161-2003.pdf", 160),
    "atkinson2004": ("acp-4-1461-2004.pdf", "https://acp.copernicus.org/articles/4/1461/2004/acp-4-1461-2004.pdf", 1460),
    "atkinson2006": ("acp-6-3625-2006.pdf", "https://acp.copernicus.org/articles/6/3625/2006/acp-6-3625-2006.pdf", 3624),
}
ALL = 1e5 / (1.380649e-23 * 298) * 1e-6            # particles in a cubic centimetre at 1 bar and 298 K
N2, O2 = 0.78 * ALL, 0.21 * ALL
SIGNS = str.maketrans({0x2212: "-", 0x2013: "-", 0x00D7: "x"})

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows():
    with open(os.path.join(HERE, "extract", "sources.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def steps():
    with open(os.path.join(HERE, "extract", "steps.txt"), encoding="utf-8") as f:
        return [line.strip().split(" ; ") for line in f if line.strip() and line[0] != "#"]


def falloff(row):
    """The constant between the two ends, by the formula of Atkinson and others 2004, pages 1468 and 1469."""
    low, high, centre = float(row["k0"]) * N2, float(row["kinf"]), math.log10(float(row["Fc"]))
    width = 0.75 - 1.27 * centre
    return low * high / (low + high) * 10 ** (centre / (1 + (math.log10(low / high) / width) ** 2))


def value(row):
    if row["kinf"]:
        return falloff(row)
    k = float(row["k298"])
    if row["paper"] == "atkinson2006" and row["row"] == "12":     # HO + CO: a part that grows with the pressure
        return k * (1 + N2 / 4.2e19)
    if row["paper"] == "atkinson2004" and row["row"] == "26":     # HO2 + HO2: row 27 adds a third partner
        return k + 5.2e-32 * N2 + 4.5e-32 * O2
    return k


def atoms(side):
    count = {}
    for part in side.split(" + "):
        words = part.split()
        n, name = (int(words[0]), words[1]) if len(words) == 2 else (1, words[0])
        for element, number in re.findall(r"([A-Z][a-z]?)(\d*)", name):
            count[element] = count.get(element, 0) + n * int(number or 1)
    return count


def check():
    table, listed = rows(), steps()
    if len(table) != 24 or len(listed) != 24:
        fault(f"{len(listed)} steps and {len(table)} rows; there must be 24 of each")
    for row, (step, constant) in zip(table, listed):
        left, right = step.split(" -> ")
        if atoms(left) != atoms(right):
            fault(f"{step}: the atoms of the two sides differ")
        if constant.removeprefix("sun ") != row["used"]:
            fault(f"{step}: the list has {constant}, and sources.csv has {row['used']}")
        if row["row"][0] != "J":
            k = value(row)
            if abs(float(row["used"]) / k - 1) > 0.025:
                fault(f"{step}: the table gives {k:.3g}, and the list has {row['used']}")
    print(len(listed), "steps checked,", len(faults), "faults")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for paper, (name, url, before) in PAPERS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                print(f"{name} is not the file that was read for this data set")
        if not shutil.which("pdftotext"):
            print("no pdftotext here; the numbers were not looked for in", name)
            continue
        for row in rows():
            if row["paper"] == paper:
                find(row, path, int(row["page"]) - before)


def find(row, path, page):
    text = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    lines = [re.sub(r"\s+", "", x.translate(SIGNS)) for x in text.splitlines()]
    if row["row"][0] == "J":
        l, m, n = row["used"].split()
        parts = [f"({row['row']})", printed(l), m, n]
        if not any(all(p in x.replace("a", "") for p in parts) for x in lines):
            fault(f"page {row['page']}: no line has {' '.join(parts)}")
        return
    begin = [i for i, x in enumerate(lines) if re.match(row["row"] + r"[A-Z13]", x)]
    for number in (row["k298"], row["k0"], row["kinf"]):
        if number and not any(printed(number) in "".join(lines[i:i + 4]) for i in begin):
            fault(f"page {row['page']}, row {row['row']}: no {printed(number)}")


def printed(number):
    """2.6e-11 as the text of the paper has it: 2.6x10-11."""
    mantissa, power = number.split("e")
    return f"{mantissa}x10{int(power)}"


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
