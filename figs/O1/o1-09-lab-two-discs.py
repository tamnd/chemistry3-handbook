"""O1, Chapter 9, fig:eli-lab-discs. The two paper discs with the letters of line 2, one by one and laid together."""

from _o1_09 import GO, LETTERS, OUT, arrow, clock, mark, page, tint, words

from chb.figlib import FULL, figure

SMALL, LARGE = ("Br", "CH3", "H"), ("H", "H", "CH3")


def disc(c, o, r, names, start, at, colour, spots=()):
    """A disc with three arms from its middle and a letter at the end of each arm, clockwise from the clock place start."""
    c.circle(o, r, n=72, fill=colour, color="ink", width=1.0)
    for k, what in enumerate(names):
        d = clock(start + 120 * k)
        p = [o[0] + at * d[0], o[1] + at * d[1]]
        c.segment(o, [o[0] + (at - 0.27) * d[0], o[1] + (at - 0.27) * d[1]], color="ink", width=1.0)
        if k in spots:
            mark(c, p, OUT if what == "Br" else GO, 0.27, 0.7)
        c.label(p, LETTERS[what], pos="center", color={"Br": OUT, "H": GO}[what] if k in spots else "ink")
    c.circle(o, 0.05, n=12, fill="ink", color=None)


@figure("o1-09-lab-two-discs", size=(FULL, 2.15), kind="drawing",
        alt="Three drawings of paper circles. A large circle with the letters H, H and CH3 near its edge. A small circle with the letters Br, CH3 and H. The small circle on the large one: Br is at the top, and "
            "one H of the large circle stands at the bottom, opposite to it.")
def two_discs(c):
    page(c, FULL, 2.15)
    paper, light = tint("#D97706", 0.88), "white"
    disc(c, (2.15, 3.15), 1.95, LARGE, 0, 1.6, paper)
    disc(c, (6.2, 3.15), 1.3, SMALL, 0, 0.85, light)
    arrow(c, (7.75, 3.15), (8.65, 3.15))
    disc(c, (11.1, 3.15), 1.95, LARGE, 180, 1.62, paper, (0,))
    disc(c, (11.1, 3.15), 1.3, SMALL, 0, 0.85, light, (0,))
    words(c, 2.15, 0.55, "large circle: the atom behind")
    words(c, 6.2, 0.55, "small circle: in front")
    words(c, 11.1, 0.55, "H opposite to Br")
