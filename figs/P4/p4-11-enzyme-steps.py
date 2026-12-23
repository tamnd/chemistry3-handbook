"""P4, Chapter 11, fig:hel-enzyme-steps. The three elementary steps of an enzyme, each in its own frame."""

from _p4_11 import BACK, FORWARD, FULL, enzyme, free, page, way

from chb.figlib import figure

STEPS = (("S comes in", "k_1", FORWARD), ("S leaves again", "k_{-1}", BACK), ("S turns into P", "k_2", FORWARD))


def bare(c, x, y, guest):
    enzyme(c, x, y, 0.62, letter="\\mathrm{E}")
    free(c, x, y + 1.5, guest)


def held(c, x, y):
    enzyme(c, x, y, 0.62, "S", letters=True, letter="\\mathrm{ES}")


@figure("p4-11-enzyme-steps", size=(FULL, 1.75), kind="mechanism",
        alt="Three frames. First: an enzyme with an empty pocket and a molecule S over it, an arrow with k 1, and the enzyme with S in its pocket. "
            "Second: the full enzyme, an arrow with k minus 1, and the empty enzyme with S over it. Third: the full enzyme, an arrow with k 2, "
            "and the empty enzyme with a molecule P over it.")
def three(c):
    page(c, FULL, 1.75)
    for i, (words, k, colour) in enumerate(STEPS):
        x, y = 0.08 + 4.5 * i, 1.0
        c.rounded_rect(x, 0.08, x + 4.3, 4.35, 0.14, color="ink", width=1.0)
        c.text((x + 2.15, 3.95), words, pos="center")
        if i == 0:
            bare(c, x + 0.9, y, "S")
            held(c, x + 3.4, y)
        else:
            held(c, x + 0.9, y)
            bare(c, x + 3.4, y, "S" if i == 1 else "P")
        way(c, (x + 1.75, y + 0.1), (x + 2.55, y + 0.1), color=colour, width=1.7)
        c.label((x + 2.15, y + 0.15), k, pos="above", gap=3, color=colour)
