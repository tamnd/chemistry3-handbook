#!/usr/bin/env python3
"""Ultraviolet filters: three spectra, the limits of the European Union, and the loss of three mixtures in the light.

usage:
  python3 -I fetch.py DIR       get the sources into DIR, and look for the numbers of the tables in them
  python3 -I fetch.py --check   check the tables only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "stelz2022.pdf": "https://par.nsf.gov/servlets/purl/10376397",
    "nitulescu2023.html": "https://www.mdpi.com/2079-9284/10/4/101",
    "ginzburg2021.xml": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8550398/fullTextXML",
    "eucosmetics2026.html": "http://publications.europa.eu/resource/celex/02009R1223-20260501",
}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    light = table("absorbance.csv")
    if [int(r["wavelength_nm"]) for r in light] != list(range(250, 401, 5)):
        fault("the spectra do not go from 250 to 400 nm in steps of 5 nm")
    for r in table("peaks.csv"):
        top = max(light, key=lambda q: float(q[r["filter"]]))
        if abs(int(top["wavelength_nm"]) - int(r["peak_nm"])) > 10:
            fault(f"{r['filter']}: the peak of the figure is at {top['wavelength_nm']} nm, and the review has {r['peak_nm']} nm")
    if [r for r in table("limits.csv") if not 0 < float(r["limit_percent"]) <= 25]:
        fault("a limit is out of range")
    print(f"{len(light)} wavelengths, {len(table('limits.csv'))} limits, {len(table('loss.csv'))} mixtures")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    words = {}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            headers = {"User-Agent": "chemistry3-handbook-fetch", "Accept": "application/xhtml+xml, */*;q=0.5", "Accept-Language": "eng"}
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        if not name.endswith(".pdf"):
            with open(path, encoding="utf-8", errors="replace") as f:
                words[name] = re.sub(r"\s+", " ", html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", " ", f.read())))
    law = words["eucosmetics2026.html"]
    law = law[law.index("LIST OF UV FILTERS ALLOWED"):]
    for r in table("limits.csv"):
        limit = r["limit_percent"].replace(".", ",")
        if not re.search(re.escape(r["name_on_the_pack_eu"]) + rf"(?! \(nano\)).{{0,420}}?\b{limit} %", law):
            fault(f"the law does not have {limit} % behind {r['name_on_the_pack_eu']}")
    for r in table("loss.csv"):
        if r["loss_percent"] + "%" not in words["ginzburg2021.xml"]:
            fault(f"the paper does not have {r['loss_percent']} %")
    for r in table("peaks.csv"):
        strong = f"{int(r['strength_L_mol_cm']):,}"
        if not re.search(rf"{strong}|{strong.replace(',', ' ')}|{r['strength_L_mol_cm']}", words["nitulescu2023.html"]):
            fault(f"the review does not have {strong}")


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
