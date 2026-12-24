"""Make the data set kettle: an electric kettle made up for this book, second by second, with a spread, and check it.

No kettle was measured, and no water was boiled for this set. This program is the source of the numbers.

The model. One kilogram of water of 15 degrees Celsius stands in a kettle. The kettle itself takes 0.50 kJ for each kelvin and is
as warm as the water. Electricity comes in with 2.20 kW. The outside loses 1.5 W for each kelvin above the room, which has
20 degrees Celsius. At 100 degrees Celsius the water boils, and what is left of the power turns water into steam. The switch that
ends the boiling in a real kettle is left out. Then each reading gets a small error of chance.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/kettle.csv
  python3 -I fetch.py --check   compare the extract with the program and test the sums of the lab, without the network
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "kettle.csv")
POWER, LOSS, ROOM, START, BOIL = 2200.0, 1.5, 20.0, 15.0, 100.0       # W, W/K, degrees Celsius
WATER, BODY = 1000 * 4.19, 500.0                                      # J/K, for 1 kg of water and for the kettle
LATENT = 2256.5                                                       # J/g at 100 degrees Celsius
END, STEP = 420, 10                                                   # s


def curve():
    """The model without errors: a list of (second, temperature, grams of water left) for each second."""
    t, m, rows, parts = START, 1000.0, [], 100
    for s in range(END + 1):
        rows.append((s, t, m))
        for _ in range(parts):
            q = (POWER - LOSS * (t - ROOM)) / parts
            if t < BOIL:
                t = min(BOIL, t + q / (WATER + BODY))
            else:
                m -= q / LATENT
    return rows


def readings():
    chance = random.Random(1843)
    out = []
    for s, t, m in curve():
        if s % STEP == 0:
            out.append((s, round(POWER / 1000 + chance.gauss(0, 0.01), 2), round(t + chance.gauss(0, 0.2), 1), round(m + chance.gauss(0, 0.5))))
    return out


def text():
    lines = ["# MADE UP: a model of a kettle with a spread of chance, for the book. Nobody measured it.", "time_s,power_kW,temperature_C,water_g"]
    return "\n".join(lines + [f"{s},{p:.2f},{t:.1f},{m}" for s, p, t, m in readings()]) + "\n"


def boils_at():
    return next(s for s, t, _ in curve() if t >= BOIL)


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
            print("fault: extract/kettle.csv is not what the program makes")
            return 1
    rows = readings()
    t0, end = boils_at(), rows[-1]
    power = sum(r[1] for r in rows) / len(rows)
    first = next(r for r in rows if r[0] >= t0)
    warm = 4.19 * (100 - rows[0][2])
    away = first[3] - end[3]
    print(f"boils after {t0} s; mean power {power:.3f} kW; into the kettle {power * t0:.0f} kJ, into the water {warm:.0f} kJ, "
          f"{100 * warm / (power * t0):.0f} percent; from {first[0]} to {end[0]} s {away} g leave, {power * (end[0] - first[0]) * 1000 / away:.0f} J/g")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
