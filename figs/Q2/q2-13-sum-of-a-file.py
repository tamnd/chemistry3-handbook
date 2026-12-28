"""Q2, Chapter 13, fig:aga-sum. One line of a raw output before and after two digits change places, and the two sums."""
import hashlib

from _q2_13 import BAD, FULL, GOOD, HYBRID, STUDY, card, figure, lines, page, tint, tt

PAIR = [(STUDY / w / "raw" / "seed-1.txt").read_bytes() for w in ("good", "broken")]
SUMS = [hashlib.sha256(b).hexdigest() for b in PAIR]
assert len(PAIR[0]) == len(PAIR[1]) == 564 and SUMS[0].startswith("31f361e5") and SUMS[1].startswith("806187c9")
LINE = [next(z for z in b.decode().splitlines() if z.split()[0] == "7.0") for b in PAIR]
SAME = [i for i in range(64) if SUMS[0][i] == SUMS[1][i]]


@figure("q2-13-sum-of-a-file", size=(FULL, 2.6), kind="drawing",
        alt="Two cards. The upper one has the line for 7.0 ps of the good file with the temperature 213, and its sum of 64 signs that begins with 31f361e5. The lower one has the same line with 231, and a sum that begins with 806187c9. The few signs that are equal at the same place are blue.")
def chart(c):
    page(c, FULL, 2.6)
    for k, (col, words) in enumerate(((GOOD, "the file on the first day"), (BAD, "two digits have changed places"))):
        y = 3.55 - 3.35 * k
        card(c, 0.1, y, 13.36, y + 2.95, color=col, fill=tint(col, 0.95))
        lines(c, 0.35, y + 2.6, words, pos="right", color=col)
        t = LINE[k].split()
        for j, w in enumerate(t):
            lines(c, 1.4 + 1.75 * j, y + 1.95, tt(w).replace("-", "−"), color=col if j == 4 else "ink")
        for r in range(2):
            for i in range(32):
                n = 32 * r + i
                c.text((0.55 + 0.395 * i, y + 1.2 - 0.62 * r), tt(SUMS[k][n]), color=HYBRID if n in SAME else "ink")
