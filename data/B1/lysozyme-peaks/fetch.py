"""Make the simulated data set lysozyme-peaks and check its numbers.

No instrument measured these peaks. The mean mass of lysozyme with four closed bridges comes from its real sequence, and a random number with a fixed seed gives each peak a small error. This program is the source of the set. It uses no network.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/peaks.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers
"""

import math
import os
import random
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract", "peaks.csv")
LETTERS = ("KVFGRCELAAAMKRHGLDNYRGYSLGNWVCAAKFESNFNTQATNRNTDGSTDYGILQINSRWWCNDGRTPGSRNLCNIPCSALLSSDITASVNCAKKIVSDGNGMNAWVAWRNRCKGTDVQAWIRGCRL")
ATOMS = {  # atoms of a residue: C, H, N, O, S
    "G": (2, 3, 1, 1, 0), "A": (3, 5, 1, 1, 0), "S": (3, 5, 1, 2, 0), "P": (5, 7, 1, 1, 0), "V": (5, 9, 1, 1, 0), "T": (4, 7, 1, 2, 0), "C": (3, 5, 1, 1, 1),
    "L": (6, 11, 1, 1, 0), "I": (6, 11, 1, 1, 0), "N": (4, 6, 2, 2, 0), "D": (4, 5, 1, 3, 0), "Q": (5, 8, 2, 2, 0), "K": (6, 12, 2, 1, 0), "E": (5, 7, 1, 3, 0),
    "M": (5, 9, 1, 1, 1), "H": (6, 7, 3, 1, 0), "F": (9, 9, 1, 1, 0), "R": (6, 12, 4, 1, 0), "Y": (9, 9, 1, 2, 0), "W": (11, 10, 2, 1, 0),
}
MEAN = (12.011, 1.008, 14.007, 15.999, 32.06)              # mean molar masses of C, H, N, O, S
PROTON, SCATTER, SEED = 1.0073, 0.04, 1989
HEAD = "peak,m_over_z,height"


def mass(bridges=4):
    chain = sum(n * m for x in LETTERS for n, m in zip(ATOMS[x], MEAN))
    return chain + 2 * MEAN[1] + MEAN[3] - 2 * MEAN[1] * bridges


def peaks():
    rnd, out = random.Random(SEED), []
    for name, z in zip("abcdef", range(8, 14)):
        place = (round(mass(), 3) + z * PROTON) / z
        out.append((name, z, round(place + rnd.gauss(0, SCATTER), 2), round(100 * math.exp(-(((z - 10.4) / 1.5) ** 2)))))
    return out


def text():
    lines = [f"# SIMULATED, not measured: from the real sequence, with a random error (seed {SEED}, spread {SCATTER}) for each peak.", HEAD]
    return "\n".join(lines + [f"{n},{x:.2f},{h}" for n, _, x, h in peaks()]) + "\n"


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        assert f.read() == text(), "the extract is not what the program makes"
    assert len(LETTERS) == 129 and LETTERS.count("C") == 8
    assert round(mass(0), 2) == 14313.18 and round(mass(4), 2) == 14305.12
    got = [z * (x - PROTON) for _, z, x, _ in peaks()]
    mean = sum(got) / 6
    spread = math.sqrt(sum((m - mean) ** 2 for m in got) / 5)
    assert round(mean, 2) == 14304.87 and round(spread, 2) == 0.43
    assert min(range(5), key=lambda n: abs(mass(n) - mean)) == 4
    print(f"ok: six peaks, mean {mean:.2f}, spread {spread:.2f}, nearest to four bridges")


if __name__ == "__main__":
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8", newline="") as f:
            f.write(text())
    elif "--check" in sys.argv:
        check()
    else:
        print(text(), end="")
