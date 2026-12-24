"""I2, Chapter 8, fig:mlo-error-ladder. A ladder drawn from memory: the count of levels that went in and came out."""

from _i2_08 import BETWEEN, FLOOR, METAL, WRONG, cross, flight, ladder, page
from chb.figlib import FULL, figure


@figure("i2-08-error-ladder-by-heart", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="A ladder with a cross. Metal nine levels, ligands six, and in the middle, from below, one, three, two, two, two, one and three. The level above the six low ones has two lines in place of three. "
            "Words: went in 9 plus 6 is 15; came out 14; one orbital is lost.")
def error_ladder_by_heart(c):
    page(c, FULL, 2.75)
    y, k = 0.95, 1.18
    ladder(c, 5.6, y, k=k, floors=(0, 1, 2, 4, 5, 6))
    _, _ = flight(c, 5.6, y + k * 2.1, 2, BETWEEN)
    c.label((6.5, y + k * 2.1), r"\mathrm{t_{2g}}", pos="right", gap=0, color=BETWEEN, size="footnotesize")
    for count, h in ((5, 2.1), (1, 3.4), (3, 4.0)):
        flight(c, 1.9, y + k * h, count, METAL, w=0.36, gap=0.1)
    flight(c, 8.9, y + k * 1.15, 6, FLOOR, w=0.3, gap=0.08)
    for x, words in ((1.9, "metal: 9"), (5.6, "complex: 14"), (8.9, "ligands: 6")):
        c.text((x, 0.35), r"\strut " + words, gap=0, color=WRONG if "14" in words else "ink")
    c.circle((5.6, y + k * 2.1), 0.75, color=WRONG, width=1.3)
    cross(c, 4.2, 6.2, r=0.24)
    c.text((10.5, 5.2), r"\strut in: $9 + 6 = 15$", pos="right", gap=0)
    c.text((10.5, 4.55), r"\strut out: 14", pos="right", gap=0, color=WRONG)
    c.text((10.5, 3.9), r"\strut one is lost", pos="right", gap=0, color="muted")
