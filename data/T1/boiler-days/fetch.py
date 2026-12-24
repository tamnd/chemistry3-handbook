"""Make the data set boiler-days, the readings of a boiler over a winter that was made up for this book, and check the sums of the lab.

Nobody measured this boiler. A small model with errors of chance gives the numbers, so this program is the source of the set.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/boiler-days.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers of lab:enr-chimney, without the network
"""

import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "boiler-days.csv")
DAYS = 120
CHANGE = 47  # the first day with the new air
SHOWN = (1, 10, 20, 30, 40, 46, 47, 48, 60, 80, 100, 120)  # the rows that the lab prints


def model():
    """One row for each day: the day, oxygen in the dry smoke (%), smoke (deg C), room (deg C), gas (m3)."""
    chance = random.Random(1897)
    cold, rows = 0.0, []
    for day in range(1, DAYS + 1):
        late = day >= CHANGE
        oxygen = (3.5 if late else 7.5) + chance.gauss(0, 0.15)
        smoke = 143 + 0.11 * day - (6 if late else 0) + chance.gauss(0, 1.2)
        room = 18 + chance.gauss(0, 0.6)
        cold = 0.8 * cold + chance.gauss(0, 1.2)  # one cold day follows another
        outside = 7 - 6 * math.sin(math.pi * day / 150) + cold
        lost = loss(oxygen, smoke, room)
        gas = 0.62 * (19 - outside) / (1 - lost / 100) + chance.gauss(0, 0.25)
        rows.append((day, round(oxygen, 1), round(smoke), round(room), round(gas, 1)))
    return rows


def excess(oxygen):
    """The excess air as a fraction, for methane, from the oxygen in the dry smoke in percent."""
    return 0.895 * oxygen / (21 - oxygen)


def loss(oxygen, smoke, room):
    """Percent of the lower heating value in the warm smoke, by the rule of the chapter."""
    return (0.041 + 0.035 * excess(oxygen)) * (smoke - room)


def text():
    lines = ["# MADE UP: our own model of a boiler with errors of chance. Nobody measured it.", "day,oxygen_percent_dry,smoke_C,room_C,gas_m3"]
    return "\n".join(lines + [f"{d},{o:.1f},{s},{r},{g:.1f}" for d, o, s, r, g in model()]) + "\n"


def mean(values):
    values = list(values)
    return sum(values) / len(values)


def lab():
    """The numbers under "What came out for us"."""
    rows = model()
    before, after = [r for r in rows if r[0] < CHANGE], [r for r in rows if r[0] >= CHANGE]
    total = sum(r[4] for r in rows)
    slope = mean(0.041 + 0.035 * excess(r[1]) for r in after)
    line = lambda part, k: sum((r[0] - mean(q[0] for q in part)) * (r[k] - mean(q[k] for q in part)) for r in part) / sum((r[0] - mean(q[0] for q in part)) ** 2 for r in part)
    ten = lambda a: mean(r[4] for r in rows if a <= r[0] < a + 10)
    return {
        "oxygen before": mean(r[1] for r in before), "oxygen after": mean(r[1] for r in after),
        "loss before": mean(loss(*r[1:4]) for r in before), "loss after": mean(loss(*r[1:4]) for r in after),
        "loss day 46": loss(*rows[45][1:4]), "loss day 47": loss(*rows[46][1:4]), "loss day 1": loss(*rows[0][1:4]), "loss day 120": loss(*rows[119][1:4]),
        "gas": total, "gas before": sum(r[4] for r in before), "gas after": sum(r[4] for r in after),
        "one degree, percent": slope, "one degree, m3": slope / 100 * total,
        "smoke, K a day": line(after, 2), "ten days before, m3 a day": ten(37), "ten days after, m3 a day": ten(47),
    }


# as printed in the lab: the value and how far the exact one may be away
PRINTED = {
    "oxygen before": (7.5, 0.05), "oxygen after": (3.5, 0.05), "loss before": (7.4, 0.05), "loss after": (6.0, 0.05),
    "loss day 46": (7.6, 0.05), "loss day 47": (5.7, 0.05), "loss day 1": (7.3, 0.05), "loss day 120": (6.3, 0.05),
    "gas": (1293, 0.5), "gas before": (484, 0.5), "gas after": (809, 0.5), "one degree, percent": (0.047, 0.0005), "one degree, m3": (0.61, 0.005),
    "smoke, K a day": (0.11, 0.005), "ten days before, m3 a day": (11.4, 0.05), "ten days after, m3 a day": (10.5, 0.05),
}


def main(argv):
    if argv == ["--write"]:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text())
        return 0
    if argv != ["--check"]:
        print(text(), end="")
        return 0
    with open(OUT, encoding="utf-8") as f:
        faults = [] if f.read() == text() else ["the extract is not what the program makes"]
    found = lab()
    faults += [f"{name}: printed {value}, found {found[name]:.4f}" for name, (value, near) in PRINTED.items() if abs(found[name] - value) > near]
    for fault in faults:
        print(fault)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
