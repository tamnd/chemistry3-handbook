"""M2, Chapter 14, fig:flp-turn-or-break. Two changes side by side: a net that turns, and a net that is taken apart and built anew. The counts are those of
the moving figure turn-or-break."""

from _m2_14 import (
    BAD,
    BOND,
    COLD,
    FULL,
    HOT,
    arrow,
    figure,
    lean,
    math,
    note,
    page,
    say,
    tint,
)

ROWS, COLS, U = 6, 8, 0.4
H = math.sqrt(3) / 2


def places(k):
    """The atoms after k steps: two columns of the square net at a time have moved over into the honeycomb at the right. Gives old and new atoms by (column, row)."""
    left = COLS - 2 * k
    old = {(i, j): (float(i), j - (ROWS - 1) / 2) for i in range(left) for j in range(ROWS)}
    x0 = left - 1 + 1.3 if left else 0.0
    new = {(p, j, s): (x0 + 3 * p + s + (0 if j % 2 == 0 else 1.5), H * (j - (ROWS - 1) / 2)) for p in range(k) for j in range(ROWS) for s in (0, 1)}
    return old, new


def bonds(atoms):
    names = list(atoms)
    return [(p, q) for i, p in enumerate(names) for q in names[i + 1:] if abs(math.dist(atoms[p], atoms[q]) - 1) < 1e-6]


ALL = len(bonds(places(0)[0]))
COUNT = [(ALL - len(bonds(places(k)[0])), len(bonds(places(k)[1]))) for k in range(5)]
assert ALL == 82 and COUNT == [(0, 0), (22, 11), (44, 27), (66, 43), (82, 59)], (ALL, COUNT)


def draw(c, x, y, k):
    old, new = places(k)
    for atoms, ink in ((old, COLD), (new, HOT)):
        for p, q in bonds(atoms):
            c.segment((x + U * atoms[p][0], y + U * atoms[p][1]), (x + U * atoms[q][0], y + U * atoms[q][1]), color=ink, width=1.6)
        for a, b in atoms.values():
            c.circle((x + U * a, y + U * b), 0.09, color="ink", width=0.6, fill=tint(ink, 0.3))


@figure("m2-14-turn-or-break", size=(FULL, 3.6), kind="drawing",
        alt="Two changes in two pictures each. Above: a net of linked squares that lean left and right, and the same net with all squares straight and a little more room; no link is cut. "
            "Below: a net in which each atom has four neighbours, and the same piece when half of it has become a honeycomb with three neighbours each and more room; between the halves is a gap.")
def turn_or_break(c):
    page(c, FULL, 3.6)
    say(c, 0.2, 8.75, r"\textit{turn}", pos="right")
    for x, a, ink in ((1.9, 15, COLD), (7.4, 0, HOT)):
        lean(c, x, 5.75, 5, 3, 0.62, a, ink=ink, first=1)
    arrow(c, (6.0, 6.6), (6.8, 6.6))
    say(c, 12.75, 6.6, "links cut:", "0")
    c.segment((0.3, 4.75), (13.1, 4.75), color="muted", width=0.6)
    say(c, 0.2, 4.35, r"\textit{break}", pos="right")
    draw(c, 2.2, 2.2, 0)
    draw(c, 7.75, 2.2, 2)
    arrow(c, (6.0, 2.2), (6.8, 2.2))
    say(c, 12.75, 2.75, "bonds cut:", "44", color=BAD)
    say(c, 12.75, 1.65, "made:", "27", color=BOND)
    note(c, 13.2, 0.35)
