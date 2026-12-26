"""Make the data set mill-day, the account of a sugar mill made up for this book, and check that it closes.

Nobody measured these streams. They are the round numbers of the authors of the book, so this program is the source of the set.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/mill-day.csv
  python3 -I fetch.py --check   compare the extract with the program and check the balances, without the network
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "mill-day.csv")

# stream: the name, then tonnes of water, sugar, fibre and other things for 100 t of cane
STREAMS = {
    1: ("cane", 70, 14, 14, 2),
    2: ("cane from the pile", 70, 14, 14, 2),
    3: ("cut cane", 70, 14, 14, 2),
    4: ("water for the press", 20, 0, 0, 0),
    5: ("wet fibre", 14, 1, 14, 0),
    6: ("juice", 76, 13, 0, 2),
    7: ("mud", 3, 0, 0, 1),
    8: ("clear juice", 73, 13, 0, 1),
    9: ("steam of the evaporator", 65, 0, 0, 0),
    10: ("syrup", 8, 13, 0, 1),
    11: ("steam from the crystals", 6.8, 0, 0, 0),
    12: ("crystals in their syrup", 3.2, 19, 0, 4),
    13: ("syrup that goes back", 2, 6, 0, 3),
    14: ("molasses", 1, 2, 0, 1),
    15: ("wet sugar", 0.2, 11, 0, 0),
    16: ("steam from the dryer", 0.2, 0, 0, 0),
    17: ("raw sugar", 0, 11, 0, 0),
}
# each line round a part of the mill: the streams that go in and the streams that come out
LINES = {
    "pile": ([1], [2]), "cutter": ([2], [3]), "press": ([3, 4], [5, 6]), "cleaning": ([6], [7, 8]), "evaporator": ([8], [9, 10]),
    "crystals": ([10, 13], [11, 12]), "spinner": ([12], [13, 14, 15]), "dryer": ([15], [16, 17]),
    "whole mill": ([1, 4], [5, 7, 9, 11, 14, 16, 17]),
}
PARTS = ("water", "sugar", "fibre", "other")


def text():
    lines = ["# OUR OWN ROUND NUMBERS, made up for the book. Nobody measured them. Tonnes for 100 t of cane.", "stream,name,water_t,sugar_t,fibre_t,other_t"]
    return "\n".join(lines + [f"{n},{row[0]}," + ",".join(f"{v:g}" for v in row[1:]) for n, row in STREAMS.items()]) + "\n"


def main(argv):
    if argv == ["--write"]:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text())
        return 0
    if argv != ["--check"]:
        print(text(), end="")
        return 0
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text():
            print("fault: extract/mill-day.csv is not what the program makes")
            return 1
    faults = 0
    for name, (into, out) in LINES.items():
        for k, part in enumerate(PARTS, 1):
            gap = sum(STREAMS[n][k] for n in into) - sum(STREAMS[n][k] for n in out)
            if abs(gap) > 1e-9:
                print(f"fault: {part} does not close round the {name}, gap {gap:g} t")
                faults += 1
    into, out = LINES["whole mill"]
    others = [n for n in into + out if n != 14]
    mass = math.hypot(*(0.01 * sum(STREAMS[n][1:]) for n in others))
    sugar = math.hypot(*(0.01 * STREAMS[n][2] for n in others))
    print(f"with 1 percent on each stream the molasses is {sum(STREAMS[14][1:]):g} t, give or take {mass:.2f} t, and its sugar {STREAMS[14][2]} t, give or take {sugar:.2f} t")
    if not (1.2 < mass < 1.35 and 0.17 < sugar < 0.19):
        print("fault: the spread is not the one in the text")
        faults += 1
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
