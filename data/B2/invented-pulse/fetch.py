"""The invented pulse of oxygen of B2, Chapter 10: a small model of a row of carriers makes the tables of extract/. Nothing here was measured.

usage:
  python3 -I fetch.py --check     compute the tables again and compare them with those of extract/
  python3 -I fetch.py --write     the same, and write them

The model. Each carrier takes one electron. r is its loaded share. An electron hops from a carrier to the next one with the speed
r (1 - r of the next one), since the giver must be loaded and the taker must be empty. The first carrier is filled with the speed 1 - r, and
the last one is emptied by oxygen with the speed 2 r x / (x + 0.1), where x is the oxygen that is left, counted in electrons for each row.
One unit of time is the mean time of one hop between a loaded giver and an empty taker. All speeds are inventions of ours.
"""

import csv
import io
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROW = "DAFCBE"                                       # the true order of the six carriers of the lab, from the food to the oxygen
PAIR = 2                                             # the third and the fourth hand their electron to and fro, 20 times as fast as a hop
FAST, FILL, BURN, STEP = 20.0, 1.0, 2.0, 0.005


def run(n, oxygen, times, pair=None):
    """The loaded shares of n carriers at the given times after oxygen comes in; oxygen=None means that it never ends."""
    def speed(s):
        r, x = s[:n], s[n]
        hop = [FILL * (1 - r[0])]
        for i in range(n - 1):
            hop.append(FAST * (r[i] - r[i + 1]) if i == pair else r[i] * (1 - r[i + 1]))
        hop.append(BURN * r[-1] * (1.0 if oxygen is None else x / (x + 0.1)))
        return [hop[i] - hop[i + 1] for i in range(n)] + [0.0 if oxygen is None else -hop[n]]

    def go(s, d, h):
        return [u + h * v for u, v in zip(s, d)]
    s, out = [1.0] * n + [oxygen or 0.0], {}
    for k in range(round(max(times) / STEP) + 1):
        for t in times:
            if round(t / STEP) == k:
                out[t] = s[:]
        a = speed(s)
        b = speed(go(s, a, STEP / 2))
        c = speed(go(s, b, STEP / 2))
        d = speed(go(s, c, STEP))
        s = [max(0.0, u + STEP / 6 * (p + 2 * q + 2 * v + w)) for u, p, q, v, w in zip(s, a, b, c, d)]
    return [out[t] for t in times]


def tables():
    """The two tables as text."""
    dice = random.Random(1936)
    states = run(6, None, (0.0, 1.0, 3.0, 40.0), PAIR)
    shares = {name: [min(99, round(100 * s[i] + dice.gauss(0, 1.0) - 1)) for s in states] for i, name in enumerate(ROW)}
    out = {}
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(("carrier", "before_percent", "just_after_percent", "a_little_later_percent", "steady_run_percent"))
    w.writerows((k, *shares[k]) for k in sorted(shares))
    out["shares.csv"] = text.getvalue()
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(("time_hops", "NAD", "Q", "cytochrome_c", "last_haem", "oxygen_electrons"))
    times = [k / 4 for k in range(81)]
    w.writerows((f"{t:g}", *(f"{v:.3f}" for v in s)) for t, s in zip(times, run(4, 4.0, times)))
    out["pulse.csv"] = text.getvalue()
    return out


def main(args):
    if args not in (["--check"], ["--write"]):
        print(__doc__)
        return 2
    bad = 0
    for name, text in tables().items():
        path = os.path.join(HERE, "extract", name)
        if args == ["--write"]:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        with open(path, encoding="utf-8", newline="") as f:
            same = f.read() == text
        print(name, "is what the model gives" if same else "FAULT: not what the model gives")
        bad += not same
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
