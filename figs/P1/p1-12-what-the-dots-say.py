"""P1, Chapter 12, fig:mag-what-the-dots-say. Two drawings of O2 with dots and lines, and two tests for each."""

from _p1_12 import DOWN, UP

from chb.figlib import FULL, figure, tint


def pair(c, x, y, upright):
    for s in (-0.09, 0.09):
        c.circle((x, y + s) if upright else (x + s, y), 0.045, fill="ink", color=None)


@figure("p1-12-what-the-dots-say", size=(FULL, 1.95), kind="drawing",
        alt="Two drawings of the molecule of oxygen. Left: a double bond and two lone pairs on each atom; it passes the "
            "test of the length and fails the test of the magnet. Right: a single bond, two lone pairs and one single "
            "electron on each atom; it passes the magnet and fails the length.")
def what_the_dots_say(c):
    c.fixed = 1.0
    for x, double in ((0, True), (7.0, False)):
        for s in (-1, 1):
            c.text((x + 0.62 * s, 0), r"\Large O")
            for a, b in ((0, 1), (1, 0)) if not double else ((0.62, 0.55), (0.62, -0.55)):
                if double:                                  # the two pairs of each atom, above and below
                    pair(c, x + s * 0.72, 0.42 if b > 0 else -0.42, False)
            if not double:
                pair(c, x + s * 0.62, 0.42, False)
                pair(c, x + s * 0.62, -0.42, False)
                c.circle((x + s * 1.0, 0), 0.055, fill=UP, color=None)
        for y in (-0.07, 0.07) if double else (0,):
            c.segment((x - 0.34, y), (x + 0.34, y), width=1.2)
        rows = (("length: a double bond, short", True), ("magnet: no single electron", False)) if double else \
            (("length: a single bond, too long", False), ("magnet: two single electrons", True))
        for k, (words, good) in enumerate(rows):
            y = -1.3 - 0.62 * k
            col = DOWN if good else UP
            c.circle((x - 2.35, y), 0.2, fill=tint(col, 0.8), color=col, width=0.8)
            if good:
                c.path([(x - 2.45, y), (x - 2.38, y - 0.09), (x - 2.24, y + 0.1)], color=col, width=1.4)
            else:
                for q in (-1, 1):
                    c.segment((x - 2.43, y - 0.08 * q), (x - 2.27, y + 0.08 * q), color=col, width=1.4)
            c.text((x - 2.1, y), words, pos="right", gap=1)
