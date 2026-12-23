"""S14, Chapter 7, fig:rng-not-a-jump. The film with jumps, which is wrong, and the film of the real ring."""

from _s14 import page
from _s14_06 import strike, tick
from _s14_07 import CC, ring, second, uneven

from chb.figlib import FULL, figure, tint

K = 0.0046
R = CC["C6H6"]


def drawn(d):
    return K * (R + 5 * (d - R))


@figure("s14-07-not-a-jump", size=(FULL, 2.15), kind="structure",
        alt="Two strips of film with five pictures each. In the upper strip the ring changes from one drawing to the other and back, and a red cross "
            "stands beside it. In the lower strip all five pictures show the same ring with six equal sides, and a green tick stands beside it.")
def film(c):
    page(c, FULL, 2.15)
    for y, jumps in ((4.05, True), (1.35, False)):
        c.polygon([(0.15, y - 1.2), (11.9, y - 1.2), (11.9, y + 1.2), (0.15, y + 1.2)], fill=tint("#374151", 0.25), color=None)
        for k in range(26):
            for s in (-1, 1):
                x = 0.38 + 0.45 * k
                c.polygon([(x - 0.1, y + s * 1.07 - 0.06), (x + 0.1, y + s * 1.07 - 0.06), (x + 0.1, y + s * 1.07 + 0.06), (x - 0.1, y + s * 1.07 + 0.06)],
                          fill="white", color=None)
        for k in range(5):
            x = 1.33 + 2.35 * k
            c.polygon([(x - 1.08, y - 0.93), (x + 1.08, y - 0.93), (x + 1.08, y + 0.93), (x - 1.08, y + 0.93)], fill="white", color=None)
            if jumps:
                one, two = (drawn(CC["C2H4"]), drawn(CC["C2H6"]))[:: 1 if k % 2 == 0 else -1]
                p = uneven((x, y), one, two)
                c.polygon(p, width=1.2)
                for n in range(k % 2, 6, 2):
                    second(c, p[n], p[(n + 1) % 6], (x, y), off=0.1, short=0.08)
            else:
                ring(c, (x, y), K * R, circle=True)
        (strike if jumps else tick)(c, 12.65, y, 0.3)
