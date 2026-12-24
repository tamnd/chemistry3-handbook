"""O2, Chapter 11, fig:dzn-three-ways. Three ways to replace a guest: who brings the pair, what stands between, who leaves."""

from _o2 import page
from _o2_11 import CENTRE, GREY, IN, OUT, POOR, Ring, arrow, bent, bond, group, heading, ion, minus, pair, panel, plus, say, tint

from chb.figlib import FULL, figure

H = 3.6
B = 0.52


def diazonium(c, r, colour=OUT):
    n, m = r.out(1, 0.95), r.out(1, 2.05)
    bond(c, r[1], n, first=0, colour=colour)
    bond(c, n, m, 3, colour=colour)
    group(c, n, "N", colour=colour)
    group(c, m, "N", colour=colour)
    plus(c, n + (0.3, 0.05))


@figure("o2-11-three-ways-to-replace", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with three rows. Row 1, Chapter 10: the ring brings the pair for E with a plus; between stands an ion with a plus on the ring; H leaves without its pair. "
            "Row 2: Nu with a minus brings the pair; between stands an ion with a minus on the ring; X leaves with the pair. Row 3: nitrogen leaves first with the pair; between stands a ring with an empty place and a plus; then Nu brings a pair.")
def ways(c):
    page(c, FULL, H)
    for x, words in ((3.35, "at the start"), (7.35, "between"), (11.6, "at the end")):
        heading(c, x, 8.8, words)
    for n, (name, low, colour) in enumerate((("the ring", "gives", OUT), ("the ring", "takes", IN), (r"N$_2$", "goes first", CENTRE))):
        y = 7.1 - 2.85 * n
        panel(c, 0.05, y - 1.4, 13.4, y + 1.35, colour, tint(colour, 0.95), 0.9)
        heading(c, 0.95, y + 0.22, name, colour)
        heading(c, 0.95, y - 0.24, low, colour)
        cy = y - 0.22 if n < 2 else y - 0.6
        a = Ring(c, 3.0, cy, B)
        spot, double = ion(1)[1]
        if n == 0:
            a.guest(1, "H", OUT)
            group(c, (4.4, cy + 0.95), "E", colour=IN)
            plus(c, (4.68, cy + 1.13))
            bent(c, a[1] + (0.3, -0.12), (4.2, cy + 0.85), 0.28)
            b = Ring(c, 7.35, cy, B, double)
            b.two(1)
            b.plus(4, 0.3)
            z = Ring(c, 10.6, cy, B)
            z.guest(1, "E", IN)
            group(c, (12.1, cy + 0.95), "H", colour=OUT)
            plus(c, (12.38, cy + 1.13))
            say(c, 12.15, cy + 0.25, "no pair")
        elif n == 1:
            a.guest(1, "X", OUT)
            group(c, (4.4, cy + 0.95), "Nu", colour=IN)
            pair(c, (4.4, cy + 0.95), 180, IN, 0.27)
            minus(c, (4.8, cy + 1.13))
            bent(c, (4.0, cy + 0.98), a[1] + (0.12, 0.1), 0.25)
            b = Ring(c, 7.35, cy, B, double)
            b.two(1, "Nu", "X", (IN, OUT))
            b.minus(4, 0.3)
            z = Ring(c, 10.6, cy, B)
            z.guest(1, "Nu", IN)
            group(c, (12.1, cy + 0.95), "X", colour=OUT)
            pair(c, (12.1, cy + 0.95), 180, OUT)
            minus(c, (12.38, cy + 1.13))
            say(c, 12.15, cy + 0.25, "with the pair")
        else:
            diazonium(c, a)
            b = Ring(c, 7.35, cy, B)
            c.circle(b.out(1, 0.33), 0.13, color=POOR, width=0.8, fill="white", dash="dashed")
            plus(c, b[1] + (0.36, 0.12))
            group(c, (8.55, cy + 0.95), "N2", colour=OUT)
            z = Ring(c, 10.6, cy, B)
            z.guest(1, "Nu", IN)
            say(c, 12.15, cy + 0.45, "Nu takes")
            say(c, 12.15, cy, "the free place")
        for x in (5.25, 9.1):
            arrow(c, (x, cy + 0.1), (x + 0.65, cy + 0.1), colour=GREY)
