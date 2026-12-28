"""The standard table of the genetic code: 64 words and 20 amino acids.

usage:
  python3 -I fetch.py --check       check the two files and count, without the network
  python3 -I fetch.py --shuffle N   compare the table with N tables of chance, without the network
  python3 -I fetch.py FOLDER        get the table of Wikipedia into FOLDER and compare all words
"""

import csv
import html
import itertools
import os
import random
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://en.wikipedia.org/wiki/DNA_and_RNA_codon_tables"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


CODE = {r["word"]: r["letter"] for r in table("words")}
WATER = {r["letter"]: float(r["hydropathy"]) for r in table("amino-acids")}


def changes():
    """All changes of one letter in the 61 words of amino acids: (place of the letter, amino acid before, amino acid after)."""
    for word, amino in CODE.items():
        for k, a in itertools.product(range(3), "UCAG"):
            if amino != "*" and a != word[k]:
                yield k, amino, CODE[word[:k] + a + word[k + 1:]]


def check():
    if len(CODE) != 64 or set(CODE) != {a + b + c for a in "UCAG" for b in "UCAG" for c in "UCAG"}:
        fault("the table does not have the 64 words")
    if len(WATER) != 20 or set(CODE.values()) != {*WATER, "*"}:
        fault("the table does not name the 20 amino acids and the stop")
    every = list(changes())
    silent = [sum(k == n and a == b for k, a, b in every) for n in range(3)]
    stop = sum(b == "*" for _, _, b in every)
    if (len(every), silent, stop) != (549, [8, 0, 126], 23):
        fault("the counts are not those of the chapter")
    print(f"{len(every)} changes of one letter: {sum(silent)} silent (by the place of the letter: {silent}), {stop} to a stop word")
    for n in range(3):
        d = [abs(WATER[a] - WATER[b]) for k, a, b in every if k == n and b != "*"]
        print(f"letter {n + 1}: mean change of the hydropathy index {sum(d) / len(d):.2f} in {len(d)} changes")


def shuffle(tries):
    pairs = [(a, b) for _, a, b in changes() if b != "*"]
    names, numbers = list(WATER), list(WATER.values())
    def mean(water, power=1):
        return sum(abs(water[a] - water[b]) ** power for a, b in pairs) / len(pairs)
    ours, squares, dice, found, better = mean(WATER), mean(WATER, 2), random.Random(20261228), [], 0
    for _ in range(tries):
        dice.shuffle(numbers)
        chance = dict(zip(names, numbers))
        found.append(mean(chance))
        better += mean(chance, 2) <= squares + 1e-9
    print(f"our table {ours:.2f}; {tries} tables of chance: mean {sum(found) / tries:.2f}, smallest {min(found):.2f}, as good or better {sum(m <= ours + 1e-9 for m in found)}, with the square of the change {better}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "tables.html")
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, encoding="utf-8") as f:
        text = html.unescape(re.sub(r"<[^>]+>", " ", f.read()))
    there = {}
    for letter, words in re.findall(r"(?:\b[A-Z][a-z]{2}, ([A-Z])|\bSTOP)\s+((?:[ACGU]{3}\b[,;]?\s*)+)", text):
        for word in re.findall(r"[ACGU]{3}", words):
            there.setdefault(word, letter or "*")
    if there != CODE:
        fault(f"the words of the page are not those of the table: {sorted(set(there.items()) ^ set(CODE.items()))}")
    print(f"{len(there)} words of the page compared")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--shuffle":
        shuffle(int(sys.argv[2]))
    elif len(sys.argv) != 2:
        sys.exit(__doc__)
    elif sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
