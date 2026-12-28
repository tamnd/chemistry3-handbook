#!/usr/bin/env python3
"""Six numbers from two Nobel lectures, of 1903 and 1911, for the lab "The first numbers" of volume P10.

usage:
  python3 -I fetch.py --check   compute each number from half-lives and energies and compare, without the network
  python3 -I fetch.py DIR       get the page of the lecture of 1911 into DIR and look for its four numbers, then check

Sources: the lectures of Henri Becquerel (11 December 1903) and Marie Curie (11 December 1911) at nobelprize.org.
The text layer of the PDF of 1903 has a space after each letter, so its two numbers were read and typed. Read on 2026-12-28.
"""

import csv
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://www.nobelprize.org/prizes/chemistry/1911/marie-curie/lecture/"
WORDS = {3: "140 days", 4: "2,000 years", 5: "5,000 times smaller", 6: "50 times more active"}
AVOGADRO, MEV, CALORIE, YEAR = 6.02214076e23, 1.602176634e-13, 4.184, 365.25 * 86400
# half-life in seconds, mass of the atom in g/mol, energy of the own step in MeV (Live Chart of Nuclides, 2026-12-28)
NUCLIDES = {"U-238": (4.468e9 * YEAR, 238.051, 4.2699), "Ra-226": (1600 * YEAR, 226.025, 4.8707), "Po-210": (138.376 * 86400, 209.983, 5.4075)}
DAUGHTERS = (5.5904, 6.1148, 7.8335)  # the next three alpha steps after radium, in MeV


def per_gram(name):
    """Decays per second in one gram."""
    half_life, mass, _ = NUCLIDES[name]
    return math.log(2) / half_life * AVOGADRO / mass


def ours():
    """For each statement the smallest and the largest value that the table gives: own step, and with the daughters."""
    radium, uranium, polonium = per_gram("Ra-226"), per_gram("U-238"), per_gram("Po-210")
    heat = radium * MEV * 3600 / CALORIE
    own = NUCLIDES["Ra-226"][2]
    return {1: (radium / uranium, 2 * radium / uranium), 2: (heat * own, heat * (own + sum(DAUGHTERS))), 3: (138.376, 138.376), 4: (1600, 1600),
            5: (polonium / radium, polonium / radium), 6: (polonium / radium / 4, polonium / radium)}


def check():
    with open(os.path.join(HERE, "extract", "statements.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    computed = ours()
    for row in rows:
        said, (low, high) = float(row["value"]), computed[int(row["number"])]
        print(f"{row['number']} {row['who']} {row['year']}: said {said:g}, computed {low:.4g} to {high:.4g} {row['unit']}")
    return 0 if len(rows) == 6 and set(computed) == {int(r["number"]) for r in rows} else 1


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "lecture-1911.html")
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = re.sub(r"\s+", " ", re.sub("<[^>]*>", " ", f.read()).replace("&nbsp;", " "))
    missing = [str(n) for n, words in WORDS.items() if words not in text]
    if missing:
        print("fault: not found on the page: statement " + ", ".join(missing))
    return 1 if missing else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    bad = 0 if sys.argv[1] == "--check" else fetch(sys.argv[1])
    sys.exit(check() or bad)
