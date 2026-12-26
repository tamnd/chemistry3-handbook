"""F7, Chapter 7, fig:apt-two-b. Two clouds with four lobes on a square, before and after a half turn about a line through two corners."""

import math

from _f7_07 import DARK, MIRROR, TURN, mark, page, polar, row, tint

from chb.figlib import FULL, figure


def lobes(c, at, r, start, first):
    for k in range(4):
        s = first * (-1) ** k
        pts = [polar(r * math.cos(math.radians(2 * a)) ** 0.75, start + 90 * k + a, at) for a in range(-45, 46, 3)]
        c.path(pts, closed=True, color=DARK, fill=tint(TURN, 0.6) if s > 0 else "white", width=0.9)
        c.label(polar(0.62 * r, start + 90 * k, at), "+" if s > 0 else "-", pos="center", color=TURN if s > 0 else MIRROR)


@figure("f7-07-two-kinds-of-b", size=(FULL, 2.2), kind="orbital",
        alt="Two pairs of pictures. Left pair: a cloud with four lobes that point at the four corners of a square, before and after a half turn about a line through two corners. It looks the same. Right pair: a cloud with four lobes that point between the corners. After the half turn plus and minus have changed places.")
def two(c):
    page(c, FULL, 2.2)
    for k, (start, name, r) in enumerate(((0, "x^2-y^2", "B1g"), (45, "xy", "B2g"))):
        for j in (0, 1):
            at = (1.75 + 3.35 * j + 6.75 * k, 3.35)
            turned = -start % 90 == start % 90 and (1 if start == 0 else -1)
            assert turned in (1, -1)
            for a in range(4):
                p = polar(1.15, 90 * a, at)
                c.segment(p, polar(1.15, 90 * a + 90, at), color="muted", width=0.8)
            if j == 0:
                c.segment(polar(1.4, 180, at), polar(1.4, 0, at), color=TURN, width=1.2)
                mark(c, polar(1.52, 0, at), 2, 0.17)
            lobes(c, at, 1.02, start, turned if j else 1)
            for a in range(4):
                c.circle(polar(1.15, 90 * a, at), 0.13, fill="#64748B", color=DARK, width=0.7)
            c.text((at[0], 1.35), ("before", "after")[j], size="small")
        c.label((3.42 + 6.75 * k, 0.5), name + r"\quad\text{in}\quad" + row(r), pos="center")
