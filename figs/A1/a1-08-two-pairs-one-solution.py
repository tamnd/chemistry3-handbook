"""A1, Chapter 8, fig:rdx-two-pairs. The ions of iron and of cerium in a corner of the flask, halfway to the end."""

import math

from _a1_08 import ANALYTE, STRUT, TITRANT, W, electron, page, spread, tint

from chb.figlib import FULL, figure

H = 2.7
GIVEN = 8                                              # iron ions that have given their electron, of 16
KINDS = [("Fe", 2, True)] * (16 - GIVEN) + [("Fe", 3, False)] * GIVEN + [("Ce", 3, True)] * GIVEN
assert sum(full for _, _, full in KINDS) == 16         # no electron is lost: 16 at the start, all on iron


@figure("a1-08-two-pairs-one-solution", size=(FULL, H), aspect="auto", kind="particles",
        alt="A field with 24 balls in a mixed order: eight iron ions with two plus charges and an electron, eight iron ions with three plus charges and an empty "
            "place, and eight cerium ions with three plus charges and an electron.")
def pairs(c):
    page(c, FULL, H)
    c.polygon([(0.1, 1.25), (W - 0.1, 1.25), (W - 0.1, 6.75), (0.1, 6.75)], fill="#F1F7FA", color="light", width=0.9, layer=0)
    places = spread(24, 0.75, 1.85, W - 0.75, 6.15, 1.2, 8)
    for k, (name, charge, full) in enumerate(KINDS):
        x, y = places[k]
        colour = TITRANT if name == "Ce" else ANALYTE
        c.circle((x, y), 0.5, n=48, fill=tint(colour, 0.62 if name == "Fe" and full else 0.88), color=colour, width=1.2)
        c.text((x, y - 0.02), f"$\\mathrm{{{name}^{{{charge}+}}}}$", color=colour)
        electron(c, x + 0.5 * math.cos(0.9), y + 0.5 * math.sin(0.9), 0.13, full)
    for x, colour, words in ((2.4, ANALYTE, "8 iron with"), (7.0, ANALYTE, "8 iron without"), (11.2, TITRANT, "8 cerium with")):
        c.text((x, 0.62), STRUT + words, color=colour)
    electron(c, 4.0, 0.62, 0.14)
    electron(c, 8.85, 0.62, 0.14, False)
    electron(c, 12.95, 0.62, 0.14)
