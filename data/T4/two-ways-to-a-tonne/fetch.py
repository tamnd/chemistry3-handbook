"""Make the data set two-ways-to-a-tonne, the invented prices of one tonne of methanol by two ways, and check the sums of the lab.

No firm has these prices. The masses follow from the equations, and one number comes from a paper. This program is the source of the set.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/two-ways-to-a-tonne.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers of lab:mtl-two-ways-to-a-tonne, without the network
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "two-ways-to-a-tonne.csv")
METHANOL, DIOXIDE, HYDROGEN = 32.042, 44.009, 2.016                     # g/mol
CO2, H2 = round(DIOXIDE / METHANOL, 2), round(3 * HYDROGEN / METHANOL, 3)   # tonnes for one tonne, from CO2 + 3 H2 -> CH3OH + H2O
SPLIT = 50                                                              # MWh for one tonne of hydrogen (schueth2026)
ROWS = (  # what, unit, from gas, from carbon dioxide, where the number comes from
    ("natural gas", "GJ", 34, 0, "invented, in the right size"),
    ("price of natural gas", "coins/GJ", 8, 0, "invented"),
    ("carbon dioxide", "t", 0, CO2, "from the equation"),
    ("price of carbon dioxide", "coins/t", 0, 50, "invented"),
    ("hydrogen made with electricity", "t", 0, H2, "from the equation"),
    ("electricity for one tonne of hydrogen", "MWh/t", 0, SPLIT, "schueth2026"),
    ("electricity for machines", "MWh", 0, 0.6, "invented, in the right size"),
    ("building and people", "coins", 90, 130, "invented"),
    ("share at equilibrium", "percent", 52, 21, "computed in the chapter"),
)


def text():
    lines = ["# INVENTED PRICES: one tonne of methanol by two ways. No firm has these prices, and the coin is invented, too.",
             "what,unit,from_gas,from_carbon_dioxide,where_from"]
    return "\n".join(lines + [f'{a},{u},{x:g},{y:g},"{w}"' for a, u, x, y, w in ROWS]) + "\n"


def lab():
    """The numbers under "What you should find"."""
    gas, dioxide = ([r[k] for r in ROWS] for k in (2, 3))
    first = gas[0] * gas[1] + gas[7]
    second = dioxide[2] * dioxide[3] + dioxide[7]
    need = dioxide[4] * dioxide[5] + dioxide[6]
    crisis = gas[0] * 40 + gas[7]
    passes = [gas[8] / 2, dioxide[8] / 2]
    return {"from gas": first, "from carbon dioxide without electricity": second, "MWh": need, "left for electricity": first - second, "same at": (first - second) / need,
            "from gas in the crisis": crisis, "same in the crisis": (crisis - second) / need, "one pass, gas": passes[0], "one pass, dioxide": passes[1],
            "rounds, gas": 100 / passes[0], "rounds, dioxide": 100 / passes[1]}


# as printed in the lab: the value and how far the exact one may be away
PRINTED = {"from gas": (362, 0.01), "from carbon dioxide without electricity": (199, 0.6), "MWh": (10.0, 0.06), "left for electricity": (163, 0.6), "same at": (16, 0.5),
           "from gas in the crisis": (1450, 0.01), "same in the crisis": (125, 0.6), "one pass, gas": (26, 0.01), "one pass, dioxide": (10.5, 0.51), "rounds, gas": (4, 0.2),
           "rounds, dioxide": (9.5, 0.51)}


def check():
    wrong = [k for k, (v, d) in PRINTED.items() if abs(lab()[k] - v) > d]
    with open(OUT, encoding="utf-8") as f:
        same = f.read() == text()
    print("extract", "is as the program makes it" if same else "DIFFERS from the program")
    print("numbers of the lab", "fit" if not wrong else "do not fit: " + ", ".join(wrong))
    return 0 if same and not wrong else 1


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8", newline="\n") as f:
            f.write(text())
    else:
        print(text(), end="")
