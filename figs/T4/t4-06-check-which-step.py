"""T4, Chapter 6, check of Section 2. Three pots with heat."""

from _t4_06 import ENERGY, FULL, figure, page, rect, says, tint, words

H = 2.0
POTS = (("A", 1.35), ("B", 3.0), ("C", 1.0))


@figure("t4-06-check-which-step", size=(FULL, H), kind="graph",
        alt="Three pots of the same size, filled to different heights with heat. Pot A holds 1.35 gigajoules, pot B 3.0 and pot C 1.0 for one tonne of acid.")
def way(c):
    page(c, FULL, H)
    for x, (name, much) in zip((2.7, 6.7, 10.7), POTS):
        top = 1.0 + 0.95 * much
        rect(c, x - 0.95, 1.0, x + 0.95, top, colour=None, width=0, fill=tint(ENERGY, 0.6))
        c.path([(x - 0.95, 4.3), (x - 0.95, 1.0), (x + 0.95, 1.0), (x + 0.95, 4.3)], color="ink", width=1.6)
        words(c, x, (1.0 + top) / 2, f"{much:g} GJ")
        words(c, x, 0.5, name)
    says(c, 13.3, 4.75, "computed for one tonne of acid")
