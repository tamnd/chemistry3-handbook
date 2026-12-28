#!/usr/bin/env python3
"""INVENTED records of P9, Chapter 2: digits like those of a die, two played labs, and photons that nobody counted.

usage:
  python3 -I fetch.py --write   write the three files of extract/
  python3 -I fetch.py --check   compare the files with what the program makes

Fixed seeds and the standard library only, so the files are the same each time.
"""

import os
import random
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract")
FIRST = "# INVENTED, made by fetch.py with a fixed seed. Nobody measured it.\n"


def digits():
    r = random.Random(902)
    return [r.randint(1, 6) for _ in range(480)]


def play(d, pos, ways):
    """120 molecules, one after the other: take digits until one of `ways` comes."""
    got, throws = dict.fromkeys(ways, 0), []
    for _ in range(120):
        k = 0
        while True:
            x = d[pos]
            pos += 1
            k += 1
            if x in got:
                got[x] += 1
                break
        throws.append(k)
    return got, sum(throws), max(throws)


def counts(n, seed):
    """n arrival times with a lifetime of 3.0 ns in 30 boxes of 0.5 ns, and the mean of all n times."""
    r = random.Random(seed)
    boxes, total = [0] * 30, 0.0
    for _ in range(n):
        t = r.expovariate(1 / 3.0)
        total += t
        if t < 15.0:
            boxes[int(t / 0.5)] += 1
    return boxes, total / n


def files():
    d = digits()
    out = {}
    s = FIRST + "line,digits\n"
    for i in range(0, 480, 40):
        row = "".join(map(str, d[i:i + 40]))
        s += f"{i // 40 + 1},{' '.join(row[j:j + 10] for j in range(0, 40, 10))}\n"
    out["digits.csv"] = s
    s = FIRST + "run,one,two,three,four,throws,longest\n"
    a, n, top = play(d, 0, (1, 2, 3))
    s += f"A,{a[1]},{a[2]},{a[3]},,{n},{top}\n"
    b, n, top = play(d, 240, (1, 2, 3, 4))
    s += f"B,{b[1]},{b[2]},{b[3]},{b[4]},{n},{top}\n"
    out["lab-by-list.csv"] = s
    three = [counts(50, 5), counts(500, 6), counts(5000, 7)]
    s = FIRST + "# mean arrival times in ns: " + ", ".join(f"{m:.2f}" for _, m in three) + "\n"
    s += "from_ns,to_ns,n50,n500,n5000\n"
    for i in range(30):
        s += f"{i * 0.5:.1f},{i * 0.5 + 0.5:.1f}," + ",".join(str(b[i]) for b, _ in three) + "\n"
    out["counts.csv"] = s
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
