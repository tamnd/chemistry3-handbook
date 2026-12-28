"""Fetch the source of the data set red-cell-steps and check the numbers.

The two tables of the section "Free energy changes" of the page "Glycolysis" of Wikipedia, https://en.wikipedia.org/wiki/Glycolysis,
CC BY-SA 4.0: the concentrations of the substances in human red blood cells, and for each of the ten steps the standard Gibbs energy at pH 7
and the value that the page computes for the cell. The page takes both tables from a textbook of biochemistry.

The values of extract/steps-2011.csv were typed from Table 4 of a paper, see CITATION.md. The check computes the ten steps from them.

usage:
  python3 -I fetch.py DIR       download the page to DIR, find each number in it again, then check
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-25. The page can change after this day; the numbers of the extract are those of this day.
"""

import csv
import hashlib
import html
import math
import os
import re
import sys
import urllib.request

URL = "https://en.wikipedia.org/wiki/Glycolysis"
HERE = os.path.dirname(os.path.abspath(__file__))
RT = 8.314462618e-3 * 310.15   # kJ/mol at 37 degrees Celsius
NAD_RATIO = 1000.0             # NAD+ : NADH, "approximately 1000" in the text of the page

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cell_values():
    """The Gibbs energy of each step in the cell, from the two tables, in kJ/mol."""
    have = {r["substance"]: float(r["mmol_per_L"]) / 1000 for r in read("concentrations.csv")}
    have.update({"water": 1.0, "NAD+": NAD_RATIO, "NADH": 1.0})
    out = []
    for r in read("steps.csv"):
        q = math.prod(have[s] for s in r["comes_out"].split(" + ")) / math.prod(have[s] for s in r["goes_in"].split(" + "))
        out.append(float(r["standard_kJ_per_mol"]) + RT * math.log(q))
    return out


def check():
    steps, cell = read("steps.csv"), cell_values()
    if len(read("concentrations.csv")) != 15 or len(steps) != 10:
        fault("want 15 concentrations and 10 steps")
    for r, g in zip(steps, cell, strict=True):
        if abs(g - float(r["page_cell_kJ_per_mol"])) > 0.21:
            fault(f"step {r['step']}: computed {g:.2f}, the page has {r['page_cell_kJ_per_mol']}")
    runs = [int(r["runs_for_one_glucose"]) for r in steps]
    whole = sum(n * float(r["standard_kJ_per_mol"]) for n, r in zip(runs, steps, strict=True)), sum(n * g for n, g in zip(runs, cell, strict=True))
    if (round(whole[0], 1), round(whole[1], 1)) != (-74.0, -98.0):
        fault(f"the sums are {whole[0]:.2f} and {whole[1]:.2f}, want -74.0 and -98.0")
    # each substance between glucose and pyruvate is made by one step and used by the next
    made = {s for r in steps for s in r["comes_out"].split(" + ")}
    used = {s for r in steps for s in r["goes_in"].split(" + ")}
    if made - used != {"NADH", "water", "pyruvate"} or used - made != {"glucose", "phosphate", "NAD+"}:
        fault("the steps do not join")
    # the second set of standard values, from the paper of 2011
    second = read("steps-2011.csv")
    paper = {r["row_of_table_4"]: float(r["value_in_the_paper_kJ_per_mol"]) for r in second}
    want = [paper["GLK"], paper["PGI"], paper["PFK"], paper["FBA"], -paper["TPI"], paper["GAP"], paper["PGK"] - paper["GAP"], -paper["PGYM"], paper["ENO"], -paper["PYK"]]
    have = [float(r["standard_kJ_per_mol"]) for r in second]
    if any(abs(a - b) > 0.001 for a, b in zip(want, have, strict=True)):
        fault("the second set does not follow from the values of the paper")
    other = [b + g - float(r["standard_kJ_per_mol"]) for b, g, r in zip(have, cell, steps, strict=True)]
    whole = sum(n * b for n, b in zip(runs, have, strict=True)), sum(n * g for n, g in zip(runs, other, strict=True))
    if abs(whole[0] + 88.45) > 0.001 or round(whole[1]) != -112:
        fault(f"the sums of the second set are {whole[0]:.2f} and {whole[1]:.2f}, want -88.45 and -112")
    print("with the second set, kJ/mol: " + " ".join(f"{g:.2f}" for g in other))
    print("ten steps in the cell, kJ/mol: " + " ".join(f"{g:.2f}" for g in cell))
    print("15 concentrations and 10 steps: " + ("good" if not faults else "not good"))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "Glycolysis.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        raw = f.read()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        if hashlib.sha256(raw).hexdigest() != f.read().split()[0]:
            print("note: the page is not the file of 2026-12-25; the numbers count")
    text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw.decode("utf-8"))).split()).replace("\u2212", "-")
    first = text[text.index("Concentrations of metabolites in"):]
    second = first[first.index("Change in free energy for each step"):]
    first = first[:first.index("The change in free energy")]
    for r in read("concentrations.csv"):
        s = r["substance"]
        # the page writes "Glucose-6-phosphate" and "P i"; no letter may stand before the name ("phosphoenolpyruvate")
        name = r"P i" if s == "phosphate" else re.escape(s).replace(r"\ ", "[ -]")
        found = re.search(r"(?<![\w,-])" + name + r" (\d+(?:\.\d+)?) ", first + " ", re.IGNORECASE)
        if not found or found.group(1) != r["mmol_per_L"]:
            fault(f"{s}: {r['mmol_per_L']} is not in the page")
    # the page puts a space before the point of a number
    numbers = re.sub(r"(\d) \.(\d)", r"\1.\2", second)
    for r in read("steps.csv"):
        pair = r["standard_kJ_per_mol"] + " " + r["page_cell_kJ_per_mol"]
        if pair not in numbers:
            fault(f"step {r['step']}: {pair} is not in the page")


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
