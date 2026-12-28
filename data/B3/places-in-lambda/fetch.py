"""Where four words of six letters stand in the DNA of the virus lambda, and how often 64 words stand in three texts.

usage:
  python3 -I fetch.py --check   check the two tables, without the network
  python3 -I fetch.py FOLDER    get the two genomes again into FOLDER, count again and compare
"""

import csv
import hashlib
import itertools
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.ebi.ac.uk/ena/browser/api/fasta/"
FILES = {"lambda.fa": "J02459.1", "ecoli.fa": "U00096.3"}
LETTERS = {"lambda": 48502, "ecoli": 4641652, "gene": 1431}
PARTNER = dict(zip("ACGT", "TGCA", strict=True))
WORDS = sorted(a + b + c + PARTNER[c] + PARTNER[b] + PARTNER[a] for a, b, c in itertools.product("ACGT", repeat=3))
FOUR = ("GAATTC", "AAGCTT", "GTCGAC", "CTGCAG")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def places(text, word):
    """The first letters of all places of the word, counted from 1. Places may overlap."""
    out, at = [], text.find(word)
    while at >= 0:
        out.append(at + 1)
        at = text.find(word, at + 1)
    return out


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    counts = {r["word"]: {k: int(r[k]) for k in LETTERS} for r in table("counts.csv")}
    if sorted(counts) != WORDS:
        fault("the table does not have the 64 words that read the same on both strands")
    found = {w: [] for w in FOUR}
    for row in table("places.csv"):
        found[row["word"]].append(int(row["first_letter"]))
    for word, at in found.items():
        if at != sorted(set(at)) or not at or at[-1] > LETTERS["lambda"] - 5:
            fault(f"the places of {word} are not in order, or one stands twice, or one is outside the text")
        if len(at) != counts[word]["lambda"]:
            fault(f"{word} has {len(at)} places in one table and {counts[word]['lambda']} in the other")
    with open(os.path.join(HERE, "..", "insulin-gene", "extract", "gene.txt"), encoding="utf-8") as f:
        gene = f.read().replace("\n", "")
    for word in WORDS:
        if len(places(gene, word)) != counts[word]["gene"]:
            fault(f"{word} has {len(places(gene, word))} places in the gene of the book")
    for key, letters in LETTERS.items():
        print(f"{key}: {letters} letters, by chance {letters / 4096:.1f} places for a word, counted {sum(c[key] for c in counts.values()) / 64:.1f} on average")
    for word in FOUR:
        print(word, len(found[word]), "places in lambda")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    text = {}
    for name, entry in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(SITE + entry, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
                f.write(page.read())
            time.sleep(1)
        with open(path, "rb") as f:
            raw = f.read()
        if hashlib.sha256(raw).hexdigest() != want[name]:
            fault(f"{name} is not the file that we read")
        text[name[:-3]] = "".join(raw.decode().split("\n")[1:])
    for key, letters in text.items():
        if len(letters) != LETTERS[key] or set(letters) != set("ACGT"):
            fault(f"{key} does not have {LETTERS[key]} letters of four kinds")
    ring = text["ecoli"] + text["ecoli"][:5]           # the genome is a ring: a word may lie across the seam of the file
    for row in table("counts.csv"):
        if (int(row["lambda"]), int(row["ecoli"])) != (len(places(text["lambda"], row["word"])), len(places(ring, row["word"]))):
            fault(f"the counts of {row['word']} are not those of the texts")
    kept = [(r["word"], int(r["first_letter"])) for r in table("places.csv")]
    if kept != [(w, p) for w in FOUR for p in places(text["lambda"], w)]:
        fault("the places are not those of the text")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
