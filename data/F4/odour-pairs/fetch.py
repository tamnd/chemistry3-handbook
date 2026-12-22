#!/usr/bin/env python3
"""Nineteen smell tests with pairs of mirror images, from two abstracts of M. Laska: check the typed facts.

usage:
  python3 -I fetch.py DIR       get the two abstracts from Europe PMC, keep them in DIR and look for each name and number in them
  python3 -I fetch.py --check   check the three tables only, without the network
"""

import csv
import hashlib
import json
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query="
DOI = {"laska1999": "10.1093/chemse/24.2.161", "laska2004": "10.1093/chemse/bjh019"}
# the names that the abstracts write in another way than we do
PRINTED = {"butan-2-ol": "2-butanol", "perillyl alcohol": "perillaalcohol", "perillaldehyde": "perillaaldehyde"}
WORDS = {
    "laska1999": ("20 subjects", "10 enantiomeric odor pairs", "6 of the 10 odor pairs", "failed to do so with 9 of the 10 tasks"),
    "laska2004": ("20 human subjects", "nine enantiomeric odor pairs", "eight of the nine odor pairs", "failed to do so with six of the nine tasks"),
}
CUT = "whereas they failed"                     # what stands before these words was told apart, what stands after them was not

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    pairs, people, skeletons = table("pairs"), {r["study"]: r for r in table("people")}, {r["pair"]: r for r in table("skeletons")}
    for study, r in people.items():
        mine = [p for p in pairs if p["study"] == study]
        yes = sum(p["told_apart"] == "yes" for p in mine)
        if len(mine) != int(r["pairs"]) or yes != int(r["group_told_apart"]):
            fault(f"{study}: {len(mine)} pairs and {yes} told apart")
        print(f"{study}: {yes} of {len(mine)} pairs told apart by the group, {r['weakest_person']} to {r['best_person']} by one person")
    if {p["pair"] for p in pairs} != set(skeletons):
        fault("the pairs and the skeletons are not the same substances")
    answers = {}
    for p in pairs:
        answers.setdefault(p["pair"], set()).add(p["told_apart"])
    for name, a in answers.items():
        if len(a) > 1:
            fault(f"{name}: the two studies do not agree")
    for r in skeletons.values():
        if r["methyl_across"] == "yes" and r["prop_1_en_2_yl_at_a_centre"] == "no" or r["oxygen_beside_methyl"] == "yes" and r["methyl_across"] == "no":
            fault(f"{r['pair']}: the three marks do not fit one another")
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (line.split() for line in f):
            if "/" not in name:                 # an abstract, which is not kept here; fetch compares it
                continue
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: line for line, name in (row.split() for row in f)}
    for study, doi in DOI.items():
        request = urllib.request.Request(SEARCH + urllib.parse.quote(f"DOI:{doi}"), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r:
            text = json.load(r)["resultList"]["result"][0]["abstractText"]
        with open(os.path.join(out, study + ".txt"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
        if hashlib.sha256((text + "\n").encode()).hexdigest() != want.get(study + ".txt"):
            fault(f"{study}: the abstract is not the one that we read")
        for words in WORDS[study]:
            if words not in text:
                fault(f"{study}: the abstract does not say '{words}'")
        at = text.index(CUT)
        halves = {"yes": text[:at], "no": text[at:text.index("(ii)")]}
        for p in table("pairs"):
            if p["study"] == study and PRINTED.get(p["pair"], p["pair"]) not in halves[p["told_apart"]]:
                fault(f"{study}: {p['pair']} is not where we say")
        time.sleep(3)
    print(f"two abstracts in {out}")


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
