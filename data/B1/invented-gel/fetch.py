"""Make the invented data set invented-gel and check its numbers.

No gel was run. Six proteins and a ladder are chosen by hand, and one straight line gives the place of each band. This program is the source of the set. It uses no random numbers and no network.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/bands.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers
"""

import math
import os
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract", "bands.csv")
START, SLOPE = 2.615, 0.035                      # log10 of the mass in kg/mol at the start line, and what it loses in 1 mm
LADDER = (250, 150, 100, 75, 50, 37, 25, 20, 15, 10)
SOUP = {"T": 30.0, "A": 110.0, "B": 26.6, "C": 36.0, "D": 31.2, "E": 150.0}
HEAD = "lane,band,mass_kg_per_mol,distance_mm"


def place(mass):
    return (START - math.log10(mass)) / SLOPE


def text():
    lines = ["# INVENTED gel: masses chosen by hand, distances computed from one straight line in fetch.py. No gel was run.", HEAD]
    lines += [f"ladder,{m},{m:.1f},{place(m):.1f}" for m in LADDER]
    lines += [f"soup,{k},{m:.1f},{place(m):.1f}" for k, m in SOUP.items()]
    return "\n".join(lines) + "\n"


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        assert f.read() == text(), "the extract is not what the program makes"
    assert [round(place(m), 1) for m in SOUP.values()] == [32.5, 16.4, 34.0, 30.2, 32.0, 12.5]
    assert abs(place(50) - place(100) - 8.6) < 0.05 and abs(place(25) - place(50) - 8.6) < 0.05
    print("ok: 10 bands of the ladder and 6 of the soup on one line")


if __name__ == "__main__":
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8", newline="") as f:
            f.write(text())
    elif "--check" in sys.argv:
        check()
    else:
        print(text(), end="")
