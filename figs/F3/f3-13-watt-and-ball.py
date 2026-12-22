"""F3, Chapter 13, fig:con-watt-and-ball. Two roads to one constant: a ball whose atoms are counted, and a balance with a coil."""

from _f3_13 import FIXED, OTHER, READ, shiny, tint

from chb.figlib import FULL, figure


@figure("f3-13-watt-and-ball", size=(FULL, 2.6), kind="apparatus",
        alt="Two drawings. On the left a ball of silicon; under it stands: count atoms, get the Avogadro constant. On the right a beam with a "
            "weight and a coil of wire on one side, and the coil hangs in a magnet; under it stands: weigh with a current, get the Planck constant. "
            "A bar between the two says: the product of both constants is known from the light of hydrogen.")
def watt_and_ball(c):
    shiny(c, 2.0, 3.7, 1.15)
    c.segment((0.5, 2.5), (3.5, 2.5), width=0.8)
    c.text((2.0, 5.35), "a ball of silicon", pos="center")
    c.text((2.0, 2.05), "count its atoms", pos="center")
    # the balance
    x, y = 11.2, 4.7
    c.polygon([(x - 0.3, 2.5), (x + 0.3, 2.5), (x, y)], fill=tint("#475569", 0.7), color="ink", width=0.7)
    c.segment((x - 1.5, y), (x + 1.5, y), width=1.6)
    left, right = x - 1.5, x + 1.5
    c.segment((right, y), (right, 3.35), width=0.7)
    c.polygon([(right - 0.35, 2.85), (right + 0.35, 2.85), (right + 0.35, 3.35), (right - 0.35, 3.35)], fill=tint("#475569", 0.5), color="ink", width=0.7)
    c.segment((left, y), (left, 4.12), width=0.7)
    c.polygon([(left - 0.38, 3.82), (left + 0.38, 3.82), (left + 0.38, 4.12), (left - 0.38, 4.12)], fill=tint("#475569", 0.4), color="ink", width=0.7)
    c.segment((left, 3.82), (left, 3.55), width=0.7)
    for k in range(4):
        c.segment((left - 0.5, 3.5 - 0.17 * k), (left + 0.5, 3.5 - 0.17 * k), color=OTHER, width=1.7)
    for side in (-1, 1):
        a, b = left + side * 0.66, left + side * 1.05
        c.polygon([(a, 2.5), (b, 2.5), (b, 3.7), (a, 3.7)], fill=tint(FIXED, 0.5), color=FIXED, width=0.7)
    c.segment((7.6, 2.5), (13.3, 2.5), width=0.8)
    c.path([(8.2, 3.95), (left - 0.42, 3.97)], color="muted", width=0.5)
    c.text((8.15, 3.95), "weight", pos="left", gap=0)
    c.path([(8.2, 3.25), (left - 0.52, 3.25)], color="muted", width=0.5)
    c.text((8.15, 3.25), "coil", pos="left", gap=0, color=OTHER)
    c.path([(8.2, 2.75), (left - 1.05, 2.75)], color="muted", width=0.5)
    c.text((8.15, 2.75), "magnet", pos="left", gap=0, color=FIXED)
    c.text((10.4, 5.35), "a balance with a coil", pos="center")
    c.text((10.4, 2.05), "hold a weight with a current", pos="center")
    # the two constants
    for at, words in ((2.0, r"N_\mathrm{A}"), (10.4, "h")):
        c.arrow((at, 1.75), (at, 1.1), width=0.9)
        c.polygon([(at - 0.75, 0.3), (at + 0.75, 0.3), (at + 0.75, 1.0), (at - 0.75, 1.0)], fill=tint(READ, 0.85), color=READ, width=0.9)
        c.label((at, 0.65), words, pos="center")
    c.segment((2.8, 0.65), (9.6, 0.65), color=READ, width=1.6)
    c.text((6.2, 0.95), "the product of the two is known", pos="center")
    c.text((6.2, 0.35), "from the light of hydrogen", pos="center")
