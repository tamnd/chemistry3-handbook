"""E3, Chapter 4, fig:egg-error-cuts. Heat as a pair of scissors, crossed out, and the same three chains whole and tied."""

from _e3_04 import FULL, GREY, INK, KINDS, card, chain, cross, figure, hook, joined, math, page, wave, words


def scissors(c, x, y, size=1.0, turn=0.0):
    def at(u, v):
        return (x + size * (u * math.cos(turn) - v * math.sin(turn)), y + size * (u * math.sin(turn) + v * math.cos(turn)))
    for s in (-1, 1):
        c.polygon([at(0, 0.05 * s), at(1.0, 0.36 * s), at(0.95, 0.2 * s), at(-0.1, -0.12 * s)], color=INK, fill="#D1D5DB", width=1.0)
        c.segment(at(0, 0), at(-0.45, -0.22 * s), color=INK, width=2.2)
        c.circle(at(-0.68, -0.31 * s), 0.22 * size, color=INK, width=2.2)


@figure("e3-04-error-heat-cuts-chains", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left, crossed out: a pair of scissors and three chains, each cut to three pieces, with eighteen ends. Right, with a hook: "
            "the same three chains are whole and tied to each other at four places, with six ends.")
def cuts(c):
    page(c, FULL, 2.7)
    for x, name in ((0.2, "18 ends"), (7.0, "6 ends")):
        card(c, x, 0.8, x + 6.2, 6.6, color=GREY)
        words(c, x + 3.1, 0.35, name)
    for k, y in enumerate((5.1, 3.6, 2.0)):
        for i in range(3):
            chain(c, wave((2.3 + 1.33 * i, y + 0.16 * (i % 2)), (3.35 + 1.33 * i, y + 0.12 * ((i + k) % 2)), 0.17, 1.4, k + i), KINDS[k], 1.8)
    scissors(c, 1.25, 3.6, 0.9)
    joined(c, 7.2, 0.35, 1.35, 1.0, 2.0)
    cross(c, 5.95, 6.1)
    hook(c, 12.7, 6.1)
