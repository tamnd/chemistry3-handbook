"""P4, Chapter 12, fig:cro-joined. Light opens a molecule in a liquid, and the pair joins again or parts."""

from _p4_12 import FULL, HIDDEN, UNDER, ball, crowd, lines, math, page, water, way

from chb.figlib import figure

ATOM = "#7C3AED"
R = 0.27
BOX = 3.35


def room(c, x0, y0, a, b, seed, bond=False):
    for q in crowd((x0, y0, x0 + BOX, y0 + 2.7), R, fixed=[(*a, 0.3), (*b, 0.3)], seed=seed, spread=1.03, shake=0.45):
        water(c, *q, R)
    if bond:
        c.segment(a, b, color=ATOM, width=4.5, layer=UNDER)
    ball(c, *a, "", ATOM, 0.3, k=0.45)
    ball(c, *b, "", ATOM, 0.3, k=0.45)
    c.rounded_rect(x0 - 0.04, y0 - 0.04, x0 + BOX + 0.04, y0 + 2.74, 0.1, color="muted", width=0.7)


@figure("p4-12-joined-again", size=(FULL, 2.7), kind="particles",
        alt="On the left, light meets a molecule of two violet atoms in a crowd of grey balls. In the middle the two atoms stand apart, but side by side in "
            "one cage. From there one arrow goes to the upper right, where the two atoms are one molecule again, and one to the lower right, where they "
            "are far apart with grey balls between them.")
def joined(c):
    page(c, FULL, 2.7)
    room(c, 0.2, 2.05, (1.6, 3.4), (2.12, 3.4), 3, bond=True)
    room(c, 4.75, 2.05, (6.1, 3.4), (6.75, 3.4), 4)
    room(c, 9.85, 3.75, (11.25, 5.1), (11.77, 5.1), 6, bond=True)
    room(c, 9.85, 0.45, (10.65, 1.25), (12.45, 2.35), 9)
    wave = [(0.45 + 0.9 * t, 6.2 - 2.35 * t) for t in [i / 80 for i in range(81)]]
    c.path([(x + 0.09 * math.sin(0.9 * i), y + 0.035 * math.sin(0.9 * i)) for i, (x, y) in enumerate(wave)] + [(1.43, 3.62)], color="#CA8A04", width=1.4, arrow="->")
    c.text((0.95, 6.2), "light", pos="right", gap=0, color="#CA8A04")
    way(c, (3.7, 3.4), (4.6, 3.4), width=1.3)
    way(c, (8.25, 3.9), (9.7, 4.9), width=1.3)
    way(c, (8.25, 2.9), (9.7, 1.9), width=1.3)
    lines(c, 1.87, 1.6, "one molecule")
    lines(c, 6.42, 1.6, "two atoms", "in one cage", color=HIDDEN)
    lines(c, 8.8, 5.15, "join", "again", step=0.42)
    lines(c, 8.8, 1.9, "part")
