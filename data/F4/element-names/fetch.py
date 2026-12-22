#!/usr/bin/env python3
"""The names of sodium, oxygen, hydrogen and lead in the languages of Wikidata (CC0).

usage:
  python3 -I fetch.py DIR       download the four records to DIR and compare them with names.csv
  python3 -I fetch.py --check   check the two tables of this folder and count the names, without the network
"""

import csv
import json
import os
import re
import sys
import time
import unicodedata
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://www.wikidata.org/wiki/Special:EntityData/{}.json"
ITEMS = {"sodium": "Q658", "oxygen": "Q629", "hydrogen": "Q556", "lead": "Q708"}
# How a name of sodium starts in each script, when the accents are taken away. Both families have it by its sound.
NATR = r"n[aа]+t|нат|νατ|նատ|նաթ|ნატ|נתר|נאטר|نتر|ناتر|ナト|나트"
SOD = (r"s[ao]+i?d|sɔd|सोडि|সোডি|સોડિ|ସୋଡ|ਸੋਡ|ಸೋಡಿ|സോഡി|சோடி|సోడి|සෝඩි|โซเดียม|ໂຊດ|សូដ|ဆိုဒီ|သိုဒီ|သူဝ်|ሶዲ|صود|سود|سوڈ|سدیم|سوډ|سوڊ|سۆد|ސޯޑ|ꯁꯣꯗ|ᱥᱚᱰ|ⴰⵚⵓⴹ")
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def plain(word):
    return "".join(c for c in unicodedata.normalize("NFD", word.lower()) if not unicodedata.combining(c))


def family(word):
    """The family of a name of sodium: natr, sod, the character that begins with the sound na, or none of these."""
    w = plain(word)
    if re.match(NATR, w) or re.match(NATR, word):
        return "natr"
    if re.match("(" + "|".join(plain(s) for s in SOD.split("|")) + ")", w) or re.match(SOD, word):
        return "sod"
    if word in ("鈉", "钠", "năk", "na̍p", "Na"):
        return "character"
    return "other"


def check(names, groups):
    have = {(r["element"], r["code"]): r for r in names}
    if len(have) != len(names):
        fault("a language stands twice")
    for e, n in Counter(r["element"] for r in names).items():
        print(f"{e}: {n} names")
    for r in groups:
        if have.get((r["element"], r["code"]), {}).get("name") != r["name"]:
            fault(f"{r['element']}, {r['code']}: the name is not the one of names.csv")
    print("sorted by hand:", dict(Counter(r["element"] + ", " + r["group"] for r in groups)))
    sodium = {r["code"]: family(r["name"]) for r in names if r["element"] == "sodium"}
    print("sodium:", dict(Counter(sodium.values())), "other:", [k for k, v in sodium.items() if v == "other"])


def fetch(names, out):
    os.makedirs(out, exist_ok=True)
    for element, item in ITEMS.items():
        path = os.path.join(out, item + ".json")
        if not os.path.exists(path):
            request = urllib.request.Request(SOURCE.format(item), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(3)
        with open(path, encoding="utf-8") as f:
            labels = json.load(f)["entities"][item]["labels"]
        now = {k: v["value"] for k, v in labels.items()}
        then = {r["code"]: r["name"] for r in names if r["element"] == element}
        print(f"{element}: {len(then)} names here, {len(now)} in the record, {sum(now.get(k) != v for k, v in then.items())} changed")


def main(args):
    if len(args) != 1:
        sys.exit(__doc__)
    names, groups = table("names.csv"), table("groups.csv")
    check(names, groups)
    if args[0] != "--check":
        fetch(names, args[0])
    return bool(faults)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
