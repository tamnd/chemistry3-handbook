"""Six messages of the gene of human insulin, INS, as Ensembl lists them.

usage:
  python3 -I fetch.py --check   check the table against the letters of the gene, without the network
  python3 -I fetch.py FOLDER    get the entry again into FOLDER and compare it with the table
"""

import csv
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://rest.ensembl.org/lookup/id/ENSG00000254647?expand=1"
GENE = os.path.join(HERE, os.pardir, "insulin-gene", "extract", "gene.txt")
BEFORE, START = 12, 251                  # letters of the entry before letter 1 of the gene of the book; the first letter of ATG, counted in the entry
CODE = dict(zip((a + b + c for a in "TCAG" for b in "TCAG" for c in "TCAG"), "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG", strict=True))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "messages.csv"), newline="", encoding="utf-8") as f:
        return [{**r, "exons": [tuple(int(n) for n in e.split("-")) for e in r["exons"].split()]} for r in csv.DictReader(f)]


def read(exons, gene):
    """The amino acids from ATG on, and whether a stop word ends them."""
    text = "".join(gene[max(a, START) - BEFORE - 1:b - BEFORE] for a, b in exons if b >= START)
    out = ""
    for i in range(0, len(text) - 2, 3):
        amino = CODE[text[i:i + 3]]
        if amino == "*":
            return out, "yes"
        out += amino
    return out, "no"


def check():
    with open(GENE, encoding="utf-8") as f:
        gene = f.read().replace("\n", "")
    proteins = {}
    for r in table():
        size = sum(b - a + 1 for a, b in r["exons"])
        if size != int(r["letters"]):
            fault(f"{r['message']}: the exons have {size} letters")
        chain, stop = read(r["exons"], gene)
        proteins[r["message"]] = chain
        if (len(chain), stop) != (int(r["amino_acids"]), r["stop_word"]):
            fault(f"{r['message']}: the letters give {len(chain)} amino acids, stop word: {stop}")
        print(f"{r['message']}: {size} letters, {len(chain)} amino acids, stop word: {stop}")
    full = proteins["INS-202"]
    if [name for name, chain in proteins.items() if chain == full] != ["INS-201", "INS-202", "INS-203"]:
        fault("not the same three messages give the chain of 110")
    short = proteins["INS-205"]
    same = next(k for k in range(len(short)) if short[k] != full[k])
    back = next(k for k in range(1, len(short)) if short[-k] != full[-k]) - 1
    print(f"INS-205 has the first {same} and the last {back} amino acids of the chain; {len(full) - len(short)} are missing")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.json")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch", "Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=120) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, encoding="utf-8") as f:
        entry = json.load(f)
    there = {}
    for t in entry["Transcript"]:
        exons = [(entry["end"] - e["end"] + 1, entry["end"] - e["start"] + 1) for e in t["Exon"]]
        there[t["display_name"]] = (t["id"], t["biotype"], exons, t["length"], t["Translation"]["length"])
    here = {r["message"]: (r["ensembl"], r["class"], r["exons"], int(r["letters"]), int(r["amino_acids"])) for r in table()}
    if there != here:
        fault("the entry of today differs from the table")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
