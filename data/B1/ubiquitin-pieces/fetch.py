"""Make the simulated data set ubiquitin-pieces and check its numbers.

No instrument measured these masses. The pieces come from the real sequences of three organisms, and a random number with a fixed seed gives each mass a small error. This program is the source of the set. It uses no network.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/masses.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers
"""

import os
import random
import re
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract", "masses.csv")
CHAINS = {
    "human": "MQIFVKTLTGKTITLEVEPSDTIENVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG",
    "yeast": "MQIFVKTLTGKTITLEVESSDTIDNVKSKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG",
    "cress": "MQIFVKTLTGKTITLEVESSDTIDNVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLADYNIQKESTLHLVLRLRGG",
}
RESIDUE = {  # the residue with the lightest isotopes
    "G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276, "V": 99.06841, "T": 101.04768, "L": 113.08406, "I": 113.08406, "N": 114.04293, "D": 115.02694,
    "Q": 128.05858, "K": 128.09496, "E": 129.04259, "M": 131.04049, "H": 137.05891, "F": 147.06841, "R": 156.10111, "Y": 163.06333,
}
WATER, PROTON, OXYGEN = 18.01056, 1.00728, 15.9949
SCATTER, SEED = 0.004, 1913
HEAD = "mass_with_one_proton"


def cut(chain):
    """The pieces of trypsin: a cut behind K and R, but not before P."""
    return re.findall(r".*?[KR](?!P)|.+$", chain)


def place(piece):
    return sum(RESIDUE[x] for x in piece) + WATER + PROTON


def masses():
    rnd = random.Random(SEED)
    return sorted(round(place(p) + (OXYGEN if p == "MQIFVK" else 0) + rnd.gauss(0, SCATTER), 3) for p in cut(CHAINS["yeast"]))


def text():
    lines = [f"# SIMULATED, not measured: from real sequences, with a random error (seed {SEED}, spread {SCATTER}) for each mass.", HEAD]
    return "\n".join(lines + [f"{m:.3f}" for m in masses()]) + "\n"


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        assert f.read() == text(), "the extract is not what the program makes"
    found = {}
    for name, chain in CHAINS.items():
        assert len(chain) == 76 and len(cut(chain)) == 12
        found[name] = sum(any(abs(m - place(p)) < 0.02 for m in masses()) for p in cut(chain))
    assert found == {"human": 9, "yeast": 11, "cress": 9}, found
    differ = [sum(a != b for a, b in zip(CHAINS["human"], CHAINS[x])) for x in ("yeast", "cress")]
    assert differ[0] == 3
    print("ok: twelve masses; pieces found", found)


if __name__ == "__main__":
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8", newline="") as f:
            f.write(text())
    elif "--check" in sys.argv:
        check()
    else:
        print(text(), end="")
