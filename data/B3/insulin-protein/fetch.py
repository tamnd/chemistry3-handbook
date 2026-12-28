"""The chain of 110 amino acids of human insulin and its parts, from UniProt P01308.

usage:
  python3 -I fetch.py --check   check the two files against the gene, without the network
  python3 -I fetch.py FOLDER    get the entry again into FOLDER and compare it
"""

import csv
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = "https://rest.uniprot.org/uniprotkb/P01308.txt"
NAMES = {("SIGNAL", ""): "signal piece", ("PEPTIDE", "Insulin B chain"): "chain B", ("PROPEP", "C peptide"): "piece that is cut out", ("PEPTIDE", "Insulin A chain"): "chain A"}
START, STOP = 239, 1358                  # the first letter of ATG and the last letter of TAG in the gene
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(*way):
    with open(os.path.join(HERE, *way), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def chain():
    with open(os.path.join(HERE, "extract", "chain.txt"), encoding="utf-8") as f:
        return f.read().strip()


def check():
    code = {r["word"].replace("U", "T"): r["letter"] for r in rows("..", "genetic-code", "extract", "words.csv")}
    with open(os.path.join(HERE, "..", "insulin-gene", "extract", "gene.txt"), encoding="utf-8") as f:
        gene = f.read().replace("\n", "")
    exons = [(int(r["first"]), int(r["last"])) for r in rows("..", "insulin-gene", "extract", "pieces.csv") if r["piece"].startswith("exon")]
    text = "".join(gene[max(a, START) - 1:min(b, STOP)] for a, b in exons)
    built = "".join(code[text[i:i + 3]] for i in range(0, len(text), 3))
    if built != chain() + "*":
        fault("the translated gene is not the chain of the entry")
    at = 1
    for r in rows("extract", "parts.csv"):
        if int(r["first"]) != at:
            fault(r["part"] + " does not begin where the part before it ends")
        at = int(r["last"]) + 1
        print(f"{r['part']:22} {r['first']:>3} to {r['last']:>3}  {chain()[int(r['first']) - 1:int(r['last'])]}")
    if at != 111:
        fault("the parts do not cover the chain")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "P01308.txt")
    if not os.path.exists(path):
        request = urllib.request.Request(ENTRY, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, encoding="utf-8") as f:
        entry = f.read()
    if re.sub(r"\s", "", entry.split("CRC64;")[1].split("//")[0]) != chain():
        fault("the chain of the entry is not the one here")
    there = set()
    for kind, first, last, more in re.findall(r"^FT   (SIGNAL|PEPTIDE|PROPEP) +(\d+)\.\.(\d+)\n((?:FT {10,}.*\n)*)", entry, flags=re.M):
        words = re.search(r'/note="([^"]*)"', more)
        there.add((NAMES[kind, words[1] if words else ""], first, last))
    if there != {(r["part"], r["first"], r["last"]) for r in rows("extract", "parts.csv") if r["part"] != "pair"}:
        fault("the parts of the entry are not those here")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
