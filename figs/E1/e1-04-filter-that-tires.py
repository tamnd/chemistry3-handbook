"""E1, Chapter 4, fig:sun-tires. What is left of the protection against UVA after two hours under a lamp, for three mixtures (Ginzburg 2021)."""

import csv

from _e1_04 import AMBER, UVA, lines, page, quad, say, tint

from chb.figlib import FULL, figure

with open("data/E1/uv-filters/extract/loss.csv", encoding="utf-8") as g:
    LEFT = [100 - float(r["loss_percent"]) for r in csv.DictReader(g)]
assert [round(v) for v in LEFT] == [84, 16, 8]


@figure("e1-04-filter-that-tires", size=(FULL, 2.2), kind="graph",
        alt="Three bars: what is left of the protection against UVA after two hours under a lamp like the sun. Four molecular filters: 84 percent. The same with fine bare grains of zinc oxide: 16 percent. "
            "With coarse bare grains: 8 percent.")
def left(c):
    page(c, FULL, 2.2)
    x0, k = 5.6, 0.062
    say(c, 0.3, 5.25, "left of the protection against UVA after two hours", pos="right")
    for y, v, words, colour in ((4.3, LEFT[0], ("four molecular filters", "in a liquid"), UVA), (2.95, LEFT[1], ("the same and fine grains", "of bare zinc oxide"), AMBER), (1.6, LEFT[2], ("the same and coarse", "grains of it"), AMBER)):
        lines(c, 0.3, y + 0.2, words, pos="right")
        quad(c, x0, y - 0.3, x0 + 100 * k, y + 0.3, fill="#F4F4F5", colour="muted", width=0.5)
        quad(c, x0, y - 0.3, x0 + v * k, y + 0.3, fill=tint(colour, 0.45), colour=colour)
        say(c, x0 + 100 * k + 0.2, y, rf"{v:.0f}\%", pos="right")
    say(c, x0 + 100 * k, 0.75, "before the lamp", "mutedtext", "left")
    c.segment((x0 + 100 * k, 1.0), (x0 + 100 * k, 4.8), color="ink", width=1.0, dash="dashed")
