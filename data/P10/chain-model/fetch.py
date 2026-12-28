#!/usr/bin/env python3
"""INVENTED records of P10, Chapter 3: digits like those of a die, played games, and a pile of counts that nobody counted.

usage:
  python3 -I fetch.py --write   write the files of extract/
  python3 -I fetch.py --check   compare the files with what the program makes

Fixed seeds and the standard library only, so the files are the same each time.
"""

import os
import random
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract")
FIRST = "# INVENTED, made by fetch.py with a fixed seed. Nobody measured it.\n"
LINES, ROUNDS = 25, 10
SECOND = 14 * 40                # the second lab begins at line 15
DAYS = (0, 2, 4, 6, 8, 10, 15, 20, 30, 40, 50, 60)


def digits():
    r = random.Random(1003)
    return [r.randint(1, 6) for _ in range(LINES * 40)]


def hundred(d):
    """100 atoms: in each round one digit for each atom that is left, and a 1 takes it away."""
    pos, left, out = 0, 100, [100]
    for _ in range(ROUNDS):
        row = d[pos:pos + left]
        pos += left
        left -= row.count(1)
        out.append(left)
    return out, pos


def two_steps(d, pos):
    """60 circles in order: a mother M changes at a 1, a daughter D leaves at 1, 2 or 3."""
    start, ring, out = pos, ["M"] * 60, [(60, 0, 0)]
    for _ in range(ROUNDS):
        for i, x in enumerate(ring):
            if x == "-":
                continue
            throw = d[pos]
            pos += 1
            if x == "M" and throw == 1:
                ring[i] = "D"
            elif x == "D" and throw <= 3:
                ring[i] = "-"
        out.append((ring.count("M"), ring.count("D"), ring.count("-")))
    return out, pos - start


def game(r, n, rounds):
    out = [n]
    for _ in range(rounds):
        out.append(sum(1 for _ in range(out[-1]) if r.randint(1, 6) != 1))
    return out


def poisson(r, mean):
    """Add waiting times until the mean is reached: how many fit in is a count with this mean."""
    n, t = 0, r.expovariate(1.0)
    while t < mean:
        n += 1
        t += r.expovariate(1.0)
    return n


def pile():
    r = random.Random(1003)
    mean = [8000 * 2 ** (-t / 3.0) + 1000 * 2 ** (-t / 20.0) for t in DAYS]
    return [poisson(r, m) for m in mean]


def files():
    d = digits()
    out = {}
    s = FIRST + "line,digits\n"
    for i in range(0, len(d), 40):
        row = "".join(map(str, d[i:i + 40]))
        s += f"{i // 40 + 1},{' '.join(row[j:j + 10] for j in range(0, 40, 10))}\n"
    out["digits.csv"] = s
    one, used = hundred(d)
    two, used2 = two_steps(d, SECOND)
    s = FIRST + f"# the first lab takes {used} digits from line 1, the second one {used2} digits from line 15\n"
    s += "round,hundred_left,mothers,daughters,gone\n"
    for k in range(ROUNDS + 1):
        s += f"{k},{one[k]},{two[k][0]},{two[k][1]},{two[k][2]}\n"
    out["labs-by-list.csv"] = s
    for name, n, rounds, seed in (("ten-games-of-100.csv", 100, 10, 1), ("ten-games-of-1000.csv", 1000, 20, 2)):
        r = random.Random(seed)
        runs = [game(r, n, rounds) for _ in range(10)]
        s = FIRST + "round," + ",".join(f"game_{i}" for i in range(1, 11)) + "\n"
        for k in range(rounds + 1):
            s += f"{k}," + ",".join(str(g[k]) for g in runs) + "\n"
        out[name] = s
    s = FIRST + "day,counts\n"
    for t, c in zip(DAYS, pile()):
        s += f"{t},{c}\n"
    out["pile.csv"] = s
    return out


def main(args):
    if args == ["--write"]:
        os.makedirs(OUT, exist_ok=True)
        for name, text in files().items():
            with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
                f.write(text)
        return 0
    if args == ["--check"]:
        bad = 0
        for name, text in files().items():
            with open(os.path.join(OUT, name), encoding="utf-8") as f:
                if f.read() != text:
                    print("fault:", name, "is not what the program makes")
                    bad = 1
        print("good" if not bad else "not good")
        return bad
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
