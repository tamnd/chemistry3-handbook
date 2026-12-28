#!/usr/bin/env python3
"""Flows of carbon between the Earth and its air (Aiuppa 2019, Fischer 2019, Kaufhold 2025): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the sources to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"aiuppa2019.html": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6443792/", "fischer2019.html": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6904619/", "kaufhold2025.pdf": "https://bg.copernicus.org/articles/22/2767/2025/bg-22-2767-2025.pdf"}
FILES = ["flows.csv", "decay.csv"]
PHRASES = {"aiuppa2019.html": ["38.7 ± 2.9", "66 to 540"], "fischer2019.html": ["51.3 ± 5.7", "1.8 ± 0.9"]}      # a page changes in its frame, so these words are looked for

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    flows = {r["flow"]: r for r in table("extract", "flows.csv")}
    small = float(flows["strongest-91"]["value"]) * 12.011 / 44.009
    print(f"the 91 strongest volcanoes give {small:.1f} million tonnes of carbon in a year")
    if abs(2 * float(flows["volcanoes-in-the-model"]["value"]) - float(flows["weathering-silicate"]["value"])) > 1e-9:
        fault("volcanoes do not give half of what silicates take up")
    for r in table("extract", "decay.csv"):
        parts = [(float(r[f"A{k}"]), float(r[f"tau{k}"])) for k in (1, 2, 3)]
        start = 280 + float(r["emissions"]) * sum(a for a, _ in parts) / 2.124
        late = sum(a * math.exp(-1e5 / tau) for a, tau in parts)
        print(f"{r['emissions']} Gt C: the shares at the peak make {start:.0f} ppm, the paper has {r['peak']}; {100 * late:.1f} percent left after 100,000 years")
        if abs(start - float(r["peak"])) > 5:
            fault("the shares do not agree with the peak")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, address in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            body = f.read()
        if hashlib.sha256(body).hexdigest() != want[name]:
            text = " ".join(re.sub(r"<[^>]+>", "", body.decode("utf-8", "replace")).split())
            for words in PHRASES.get(name, []):
                if words not in text:
                    fault(f"{name}: {words} is not on the page any more")
            if name not in PHRASES:
                fault(f"{name} is not the file of 2026-12-28; compare the numbers by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    for name in FILES:
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings are not the same")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
