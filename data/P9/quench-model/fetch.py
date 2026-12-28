#!/usr/bin/env python3
"""INVENTED records of P9, Chapter 6: digits like those of a die with two played runs, five tubes with a partner that has no name, and photons that nobody counted.

usage:
  python3 -I fetch.py --write   write the four files of extract/
  python3 -I fetch.py --check   compare the files with what the program makes

Fixed seeds and the standard library only, so the files are the same each time.
"""

import os
import random
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract")
FIRST = "# INVENTED, made by fetch.py with a fixed seed. Nobody measured it.\n"


def digits():
    r = random.Random(909)
    return [r.randint(1, 6) for _ in range(480)]


def play(d, pos, ways, n):
    """n molecules, one after the other: take digits until one of `ways` comes."""
    got, throws = dict.fromkeys(ways, 0), 0
    for _ in range(n):
        while True:
            x = d[pos]
            pos += 1
            throws += 1
            if x in got:
                got[x] += 1
                break
    return got, throws


def tubes():
    """Five tubes: 20000 photons without a partner, K = 60 L/mol, 12.0 ns, a collision. The counts scatter with their root, the times with 0.1 ns."""
    r = random.Random(61)
    for c in (0, 5, 10, 15, 20):
        f = 1 + 60 * c / 1000
        n = 20000 / f
        yield c, round((n + r.gauss(0, 1) * n ** 0.5) / 10) * 10, round(12.0 / f + r.gauss(0, 0.1), 1)


def decays():
    """Photons in boxes of 2 ns: 4000 molecules with 10 ns; half of them dark from the start; all of them with 5 ns, of which half give light."""
    r = random.Random(62)
    boxes = [[0] * 20 for _ in range(3)]
    for k, (n, tau) in enumerate(((4000, 10.0), (2000, 10.0), (2000, 5.0))):
        for _ in range(n):
            t = r.expovariate(1 / tau)
            if t < 40:
                boxes[k][int(t / 2)] += 1
    return boxes


def files():
    d = digits()
    out = {}
    s = FIRST + "line,digits\n"
    for i in range(0, 480, 40):
        row = "".join(map(str, d[i:i + 40]))
        s += f"{i // 40 + 1},{' '.join(row[j:j + 10] for j in range(0, 40, 10))}\n"
    out["digits.csv"] = s
    s = FIRST + "run,molecules,one,two,three,four,throws\n"
    a, n = play(d, 0, (1, 2, 3, 4), 120)
    s += f"thief,120,{a[1]},{a[2]},{a[3]},{a[4]},{n}\n"
    b, n = play(d, 240, (1, 2, 3), 90)
    s += f"pairs,90,{b[1]},{b[2]},{b[3]},,{n}\n"
    out["lab-by-list.csv"] = s
    out["tubes.csv"] = FIRST + "partner_mmol_per_l,photons,lifetime_ns\n" + "".join(f"{c},{n},{t:.1f}\n" for c, n, t in tubes())
    b = decays()
    s = FIRST + "from_ns,to_ns,alone,glass_a,glass_b\n"
    out["decays.csv"] = s + "".join(f"{2 * i},{2 * i + 2},{b[0][i]},{b[1][i]},{b[2][i]}\n" for i in range(20))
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
        print("not good" if bad else "good")
        return bad
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
