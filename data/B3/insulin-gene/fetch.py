"""The gene of human insulin, INS: 1431 letters and the five pieces of its message.

usage:
  python3 -I fetch.py --check   check the two files, without the network
  python3 -I fetch.py FOLDER    get the letters and the places again into FOLDER and compare them
"""

import csv
import hashlib
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://rest.ensembl.org/"
FILES = {"gene.txt": ("sequence/id/ENST00000381330?type=genomic", "text/plain"), "places.json": ("lookup/id/ENST00000381330?expand=1", "application/json")}
CODE = dict(zip((a + b + c for a in "TCAG" for b in "TCAG" for c in "TCAG"), "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG", strict=True))
PROTEIN = ("MALWMRLLPLLALLALWGPDPAAA" "FVNQHLCGSHLVEALYLVCGERGFFYTPKT" "RR" "EAEDLQVGQVELGGGPGAGSLQPLALEGSLQ" "KR" "GIVEQCCTSICSLYQLENYCN")
START, STOP = 239, 1358                  # the first letter of the word ATG and the last letter of the word TAG, counted in the gene
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read():
    with open(os.path.join(HERE, "extract", "gene.txt"), encoding="utf-8") as f:
        gene = f.read().replace("\n", "")
    with open(os.path.join(HERE, "extract", "pieces.csv"), newline="", encoding="utf-8") as f:
        pieces = [(r["piece"], int(r["first"]), int(r["last"]), int(r["letters"])) for r in csv.DictReader(f)]
    return gene, pieces


def check():
    gene, pieces = read()
    if len(gene) != 1431 or set(gene) != set("ACGT"):
        fault("the gene does not have 1431 letters of four kinds")
    at = 1
    for name, first, last, letters in pieces:
        if first != at or last - first + 1 != letters:
            fault(f"{name} does not begin where the piece before it ends, or its count is wrong")
        at = last + 1
        if name.startswith("intron") and (gene[first - 1:first + 1], gene[last - 2:last]) != ("GT", "AG"):
            fault(f"{name} does not begin with GT and end with AG")
    if at != 1432:
        fault("the pieces do not cover the gene")
    text = "".join(gene[max(first, START) - 1:min(last, STOP)] for name, first, last, _ in pieces if name.startswith("exon"))
    words = "".join(CODE[text[i:i + 3]] for i in range(0, len(text) - 2, 3))
    if len(text) != 333 or words != PROTEIN + "*":
        fault("the text from the start word to the stop word does not give the 110 amino acids")
    message = sum(p[3] for p in pieces if p[0].startswith("exon"))
    print(f"{len(gene)} letters, {len(pieces)} pieces, message of {message} letters, {len(words) - 1} amino acids")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, (way, kind) in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(SITE + way, headers={"User-Agent": "chemistry3-handbook-fetch", "Content-Type": kind})
            with urllib.request.urlopen(request, timeout=120) as page, open(path, "wb") as f:
                f.write(page.read())
            time.sleep(1)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    with open(os.path.join(out, "gene.txt"), "rb") as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != want["gene.txt"]:
        fault("gene.txt is not the file that we read")
    gene, pieces = read()
    if raw.decode().strip() != gene:
        fault("the letters are not those of the table")
    with open(os.path.join(out, "places.json"), encoding="utf-8") as f:
        entry = json.load(f)
    # The gene lies on the reverse strand: the last place on the chromosome is its first letter.
    exons = [(entry["end"] - e["end"] + 1, entry["end"] - e["start"] + 1) for e in entry["Exon"]]
    if exons != [(first, last) for name, first, last, _ in pieces if name.startswith("exon")]:
        fault("the exons are not those of the table")
    if (entry["end"] - entry["Translation"]["end"] + 1, entry["end"] - entry["Translation"]["start"] + 1) != (START, STOP):
        fault("the start and the stop are not those of this program")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
