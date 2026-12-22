"""F1, Chapter 9, fig:eig-two-levels. Two equal levels with a coupling, filled with two electrons and with four."""

from _f1_09 import KEEP, OTHER

from chb.figlib import FULL, figure


def electrons(c, x, y, n):
    """n electrons on a level line at (x, y): an arrow up, then an arrow down."""
    for s, d in (((-0.13, 1), (0.13, -1)) if n == 2 else ((0, 1),)):
        c.arrow((x + s, y - 0.32 * d), (x + s, y + 0.32 * d), color="ink", width=1.3)


@figure("f1-09-two-levels", size=(FULL, 2.4), panels=2, kind="drawing",
        alt="Two diagrams of levels. Hydrogen: one electron on each outer line, and both electrons on the lower middle line. Helium: two "
            "electrons on each outer line, two on the lower middle line and two on the upper one. The middle lines lie as far below as "
            "above the outer ones.")
def two_levels(*cs):
    for c, n, s, words in zip(cs, (1, 2), ("H", "He"), ("two electrons: a gain", "four electrons: no gain"), strict=True):
        for x in (0, 4.4):
            c.path([(x, 0), (x + 1.1, 0)], color="ink", width=2.2)
            electrons(c, x + 0.55, 0, n)
            c.text((x + 0.55, -0.62), s, pos="center", gap=0)
        for y, k, m in ((-1.2, KEEP, 2), (1.2, OTHER, 2 * n - 2)):
            c.path([(2.2, y), (3.3, y)], color=k, width=2.2)
            if m:
                electrons(c, 2.75, y, m)
            for a, b in ((1.1, 2.2), (4.4, 3.3)):
                c.path([(a, 0), (b, y)], color="muted", width=0.7, dash="dotted")
        c.text((2.75, -1.78), "the sum (1, 1)", pos="center", gap=0, color=KEEP)
        c.text((2.75, 1.8), "the difference (1, −1)", pos="center", gap=0, color=OTHER)
        c.label((2.68, -0.55), "|\\beta|", pos="left", color="muted")
        c.path([(1.1, 0), (4.4, 0)], color="muted", width=0.6, dash="dashed")
        c.arrow((2.75, -0.04), (2.75, -0.84), color="muted", width=0.8)
        c.view(-0.4, 5.9, -2.05, 2.05)
        c.caption = words
