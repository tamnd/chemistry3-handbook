"""Make the simulated data set copper-plates and check its numbers.

Nobody weighed these plates. This program makes the masses, so the program is the source of the set. It uses the random
numbers of Python (random.Random, https://docs.python.org/3/library/random.html) with a fixed seed.

usage:
  python3 -I fetch.py           print the readings
  python3 -I fetch.py --write   write extract/runs.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers, without the network
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "runs.csv")

SEED = 12
F = 96485.33212                                                      # C/mol
COPPER = 63.546                                                      # g/mol
RUNS = ((0.200, 10), (0.200, 20), (0.200, 30), (0.200, 40), (0.300, 20))   # what the ammeter shows in A, the time in min
TRUE = 1.02        # the current that flows, for each ampere that the ammeter shows
WEIGHING = 1.0     # mg, the standard deviation of one weighing; each mass is the difference of two
FLAKE = 13.0       # mg, falls off the cathode in run 4
HEAD = "run,ammeter_A,time_min,cathode_gain_mg,anode_loss_mg"


def law(charge):
    return 1000 * COPPER * charge / (2 * F)                          # mg


def readings(seed=SEED):
    rng = random.Random(seed)

    def error():
        return rng.gauss(0, WEIGHING) - rng.gauss(0, WEIGHING)
    charges = [i * t * 60 for i, t in RUNS]
    gain = [round(law(TRUE * q) + error() - (FLAKE if n == 3 else 0)) for n, q in enumerate(charges)]
    loss = [round(law(TRUE * q) + error()) for q in charges]
    return [(n + 1, i, t, gain[n], loss[n]) for n, (i, t) in enumerate(RUNS)]


def faraday(pairs):
    """F and its standard error from pairs of charge in C and mass in mg, with a line through zero."""
    xx = sum(q * q for q, _ in pairs)
    b = sum(q * m for q, m in pairs) / xx
    s = (sum((m - b * q) ** 2 for q, m in pairs) / (len(pairs) - 1) / xx) ** 0.5
    f = 1000 * COPPER / (2 * b)
    return f, f * s / b


def both(rows):
    """F without the cathode of run 4, and F with all ten masses."""
    loss = [(i * t * 60, b) for _, i, t, _, b in rows]
    gain = [(n, (i * t * 60, a)) for n, i, t, a, _ in rows]
    return faraday(loss + [p for n, p in gain if n != 4]), faraday(loss + [p for _, p in gain])


def text(rows):
    lines = ["# SIMULATED masses of two copper plates, made by fetch.py. Nobody weighed them.", HEAD]
    return "\n".join(lines + [f"{n},{i:.3f},{t},{a},{b}" for n, i, t, a, b in rows]) + "\n"


def main(argv):
    rows = readings()
    if argv == ["--write"]:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text(rows))
    elif argv == ["--check"]:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text(rows):
                print("fault: extract/runs.csv is not what the program makes")
                return 1
        (nine, u), (ten, v) = both(rows)
        if abs(nine - F / TRUE) > 3 * u or abs(ten - F) > v:
            print("fault: the masses do not show the two mistakes that the lab asks about")
            return 1
        print(f"F from nine masses {nine:.0f} with {u:.0f}, from all ten {ten:.0f} with {v:.0f} C/mol")
    else:
        print(text(rows), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
