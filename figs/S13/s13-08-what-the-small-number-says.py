"""S13, Chapter 8, fig:men-what-the-small-number-says. Three formulas, and what stands behind each."""

from _s13 import page
from _s13_08 import ball
from _s13_tags import part

from chb.figlib import FULL, figure

RED, GREY, BLACK, GREEN, VIOLET = "#BE123C", "#475569", "#1F2328", "#15803D", "#6D28D9"


@figure("s13-08-what-the-small-number-says", size=(FULL, 2.7), kind="drawing",
        alt="Three formulas with lines to their parts. H2O: two atoms of hydrogen, one atom of oxygen, and the 1 is not written. CO2: one atom of "
            "carbon, two atoms of oxygen. NaCl: one sodium for each chlorine. Over them a molecule of water, a molecule of carbon "
            "dioxide and a piece of a salt crystal with two sorts of balls in turn.")
def small(c):
    page(c, FULL, 2.7)
    for x in (4.35, 9.0):
        c.segment((x, 0.3), (x, 6.6), color="light", width=0.8)
    # the pictures
    for s in (-1, 1):
        ball(c, 2.15 + 0.42 * s, 5.35, 0.27, GREY, 0.8)
    ball(c, 2.15, 5.65, 0.42, RED, 0.45)
    for s in (-1, 1):
        ball(c, 6.7 + 0.66 * s, 5.55, 0.4, RED, 0.45)
    ball(c, 6.7, 5.55, 0.4, BLACK, 0.45)
    for i in range(6):
        for j in range(3):
            na = (i + j) % 2 == 0
            ball(c, 10.1 + 0.46 * i, 5.1 + 0.46 * j, 0.17 if na else 0.27, VIOLET if na else GREEN, 0.5)
    # the formulas, letter by letter, so that the lines find their parts
    for x, letters in ((2.15, (("H", -0.45, 0), ("2", -0.1, 1), ("O", 0.35, 0))), (6.7, (("C", -0.45, 0), ("O", 0.05, 0), ("2", 0.42, 1))),
                       (11.25, (("Na", -0.3, 0), ("Cl", 0.4, 0)))):
        for t, dx, low in letters:
            c.label((x + dx, 3.35 - 0.16 * low), rf"\mathrm{{{t}}}", pos="center", size="large" if low else "LARGE")
    part(c, (2.05, 3.2), r"\strut 2 hydrogen", (1.35, 1.9), colour=GREY, pos="below", gap=0.3)
    part(c, (2.5, 3.35), r"\strut 1 oxygen", (3.2, 1.3), colour=RED, pos="below", gap=0.35)
    part(c, (6.25, 3.35), r"\strut 1 carbon", (5.6, 1.3), colour=BLACK, pos="below", gap=0.35)
    part(c, (7.12, 3.2), r"\strut 2 oxygen", (7.8, 1.9), colour=RED, pos="below", gap=0.3)
    part(c, (10.95, 3.35), r"\strut 1 sodium", (10.25, 1.9), colour=VIOLET, pos="below", gap=0.35)
    part(c, (11.65, 3.35), r"\strut for 1 chlorine", (12.0, 1.3), colour=GREEN, pos="below", gap=0.35)
    for x, t in ((2.15, "a molecule"), (6.7, "a molecule"), (11.25, "a piece of a crystal")):
        c.text((x, 4.35), t, size="footnotesize", color="mutedtext")
