"""Make the invented data set invented-blood-pairs and check its numbers.

The ten pairs belong to no person. We chose them by hand, so this program is the source of the set. It uses no random numbers and no network.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/pairs.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers
"""

import math
import os
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract", "pairs.csv")
PKA = 6.1
# pair: hydrogencarbonate and dissolved carbon dioxide, both in mmol/L, chosen by hand
PAIRS = {
    "A": (24.0, 1.20), "B": (24.0, 1.80), "C": (16.0, 1.20), "D": (24.0, 0.80), "E": (32.0, 1.20),
    "F": (16.0, 0.80), "G": (32.0, 1.60), "H": (12.0, 0.90), "I": (30.0, 2.00), "J": (26.0, 0.70),
}
HEAD = "pair,hydrogencarbonate_mmol_per_l,carbon_dioxide_mmol_per_l,ratio,ph"


def ph(base, gas):
    return PKA + math.log10(base / gas)


def text():
    lines = ["# INVENTED pairs of numbers, chosen by hand in fetch.py. They belong to no person. Do not read a blood test with them.", HEAD]
    lines += [f"{k},{b:.1f},{g:.2f},{b / g:.1f},{ph(b, g):.2f}" for k, (b, g) in PAIRS.items()]
    return "\n".join(lines) + "\n"


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        assert f.read() == text(), "the extract is not what the program makes"
    got = [round(ph(*p), 2) for p in PAIRS.values()]
    assert got == [7.40, 7.22, 7.22, 7.58, 7.53, 7.40, 7.40, 7.22, 7.28, 7.67]
    assert [k for k, (b, g) in PAIRS.items() if abs(b / g - 20) < 1e-9] == ["A", "F", "G"]
    # an open bottle: 2 mmol/L of acid takes 2 from the left number, and the right number stays
    drop = {k: ph(PAIRS[k][0] - 2, PAIRS[k][1]) - ph(*PAIRS[k]) for k in "AF"}
    assert round(drop["A"], 3) == -0.038 and round(drop["F"], 3) == -0.058
    print("ok: 10 pairs, three of them with pH 7.40")


if __name__ == "__main__":
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8", newline="") as f:
            f.write(text())
    elif "--check" in sys.argv:
        check()
    else:
        print(text(), end="")
