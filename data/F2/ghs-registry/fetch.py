#!/usr/bin/env python3
"""The hazard classes of the substances in the registry of this series, on one day.

The source is the folder substances/ of the repository at one commit. A line `ghs:` there has what Annex VI of
Regulation (EC) No 1272/2008 says about the substance, or `none` when the annex has no entry for it.

usage:
  python3 -I fetch.py DIR       download the folder substances/ of the commit to DIR, make the table again and compare
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import io
import os
import re
import string
import sys
import urllib.error
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "extract", "registry.csv")
COMMIT = "0a94e9de583a0ff0e10a3df3c809c0de4661f28c"
RAW = "https://raw.githubusercontent.com/tamnd/chemistry3-handbook/{}/substances/{}.yaml"
COLUMNS = ["id", "name", "kind", "entry", "signal", "pictograms", "statements"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def records(text):
    """The rows of one file. Each record begins with `- id:`, and its line `ghs:` is one map in braces."""
    for part in re.split(r"(?m)^- (?=id:)", text)[1:]:
        ghs = re.search(r"(?m)^  ghs: \{(.*)\}", part)[1]
        lists = {k: v.replace(",", "") for k, v in re.findall(r"(\w+): \[([^\]]*)\]", ghs)}
        word = dict(re.findall(r"(\w+): ([^,\[\]]+)", ghs))
        yield {"id": re.search(r"^id: (\S+)", part)[1], "name": re.search(r"(?m)^    en: (.*)$", part)[1].strip('"'),
               "kind": re.search(r"(?m)^  kind: (\S+)", part)[1], "entry": word["clp"].strip('"'), "signal": word.get("signal", ""),
               "pictograms": lists.get("pictograms", ""), "statements": lists.get("statements", "")}


def text_of(rows):
    out = io.StringIO()
    w = csv.DictWriter(out, COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


def rows():
    with open(TABLE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(table):
    """The counts of the lab lab:lbl-registry-count."""
    listed = [r for r in table if r["entry"] != "none"]
    if (len(table), len(listed), len({r["id"] for r in table})) != (262, 108, 262):
        fault(f"{len(table)} substances, {len(listed)} in the annex")
    if Counter(r["signal"] for r in listed) != {"danger": 86, "warning": 22}:
        fault("the signal words")
    if Counter(p for r in listed for p in r["pictograms"].split()) != {"GHS02": 36, "GHS03": 9, "GHS04": 25, "GHS05": 40, "GHS06": 30,
                                                                       "GHS07": 44, "GHS08": 31, "GHS09": 37}:
        fault("the pictograms")
    if Counter((len(r["pictograms"].split()), r["signal"]) for r in listed) != {
            (1, "danger"): 13, (1, "warning"): 17, (2, "danger"): 26, (2, "warning"): 4, (3, "danger"): 31, (3, "warning"): 1,
            (4, "danger"): 14, (5, "danger"): 2}:
        fault("the pictograms against the signal word")
    family = Counter(f for r in listed for f in {s[1] for s in r["statements"].split() if s[0] == "H"})
    if family != {"2": 46, "3": 95, "4": 38}:
        fault(f"the families {dict(family)}")
    if sum(r["kind"] == "ion" for r in table if r["entry"] == "none") != 23 or any(r["kind"] == "ion" for r in listed):
        fault("the ions")
    for r in table:
        if (r["entry"] == "none") != (not r["signal"] and not r["pictograms"] and not r["statements"]):
            fault(f"{r['id']}: a word without an entry, or an entry without a word")
    print(f"{len(table)} substances, {len(listed)} of them with an entry in Annex VI")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    got = []
    for letter in string.ascii_lowercase:
        path = os.path.join(out, letter + ".yaml")
        if not os.path.exists(path):
            request = urllib.request.Request(RAW.format(COMMIT, letter), headers={"User-Agent": "chemistry3-handbook-fetch"})
            try:
                with urllib.request.urlopen(request, timeout=60) as page:
                    data = page.read()
            except urllib.error.HTTPError as e:
                if e.code != 404:
                    raise
                continue                                      # no substance begins with this letter
            with open(path, "wb") as f:
                f.write(data)
        with open(path, encoding="utf-8") as f:
            got += records(f.read())
    return got


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        text = text_of(fetch(sys.argv[1]))
        with open(TABLE, "rb") as f:
            if hashlib.sha256(f.read()).digest() != hashlib.sha256(text.encode()).digest():
                fault("the table is not the one of the commit")
    check(rows())
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main()
