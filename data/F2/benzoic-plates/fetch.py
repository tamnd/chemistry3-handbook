"""Make the invented data set benzoic-plates and check its numbers.

Nobody did these four recrystallizations. This program makes the masses, so the program is the source of the set. The solubility of benzoic acid in it is from Seidell 1919, the data set solubility-curves (https://archive.org/details/2ndsolubilitieso00seiduoft). It uses no random numbers.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/plates.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers, without the network
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "plates.csv")

HOLDS = {20: 0.290, 0: 0.170}     # g of benzoic acid in 100 g of water, Seidell 1919
ACID = 90                         # percent of the raw solid; the other 10 percent are dirt that dissolves well
ON_THE_WAY = 3                    # percent of the raw solid that stay in washes and on papers, the same for each group
# group: water in g for each g of the raw solid, the temperature at the end, dirt shut in the crystals and water on them on the first day, both in percent of the raw solid
GROUPS = {
    "A": (25, 20, 0, 6),
    "B": (100, 20, 0, 6),         # four times the water
    "C": (25, 0, 5, 10),          # from the hot plate into ice
    "D": (25, 20, 0, 32),         # weighed after an hour
}
MELTS = {"raw": (110, 117), "A": (121, 122), "B": (121, 122), "C": (115, 119), "D": (104, 118)}     # chosen by hand, in degrees Celsius
HEAD = "group,first_day_percent,third_day_percent,melting_begins_c,melting_ends_c"


def best(name):
    """The most pure acid that can be on the plate, in percent of the raw solid."""
    water, end, _, _ = GROUPS[name]
    return ACID - water * HOLDS[end]


def readings():
    rows = [("raw", "", "", *MELTS["raw"])]
    for name, (_, _, dirt, wet) in GROUPS.items():
        dry = round(best(name) - ON_THE_WAY + dirt)
        rows.append((name, dry + wet, "" if name == "D" else dry, *MELTS[name]))
    return rows


def text(rows):
    lines = ["# INVENTED masses, in percent of the raw solid, and melting ranges, made by fetch.py. Nobody measured them.", HEAD]
    return "\n".join(lines + [",".join(str(x) for x in r) for r in rows]) + "\n"


def check(rows):
    with open(OUT, encoding="utf-8", newline="") as f:
        assert f.read() == text(rows), "the extract is not what the program makes"
    assert [round(best(k)) for k in "ABC"] == [83, 61, 86]
    dry = {r[0]: r[2] for r in rows}
    assert (dry["A"], dry["B"], dry["C"]) == (80, 58, 88)
    assert dry["C"] > best("C") and dry["A"] < best("A") and dry["B"] < best("B")
    assert {r[0]: r[1] for r in rows}["D"] == 112
    print("ok: 4 groups, and the best values 83, 61 and 86 percent")


if __name__ == "__main__":
    made = readings()
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8", newline="") as f:
            f.write(text(made))
    elif "--check" in sys.argv:
        check(made)
    else:
        print(text(made), end="")
