"""E1, Chapter 14, fig:day-three-views. Juice and a drop of iodine: what you see, what the particles do, what the symbols say."""

from _e1_14 import CLEAR, IODINE, JUICE, cup, drop, say, syringe

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"


@figure("e1-14-orange-in-three-views", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views. What you see: a cup of yellow juice, a syringe over it and a brown cloud under the surface. What the particles do: a molecule of "
            "vitamin C and a pair of iodine atoms go in, and changed vitamin C and two single iodide ions come out. What the symbols say: C6H8O6 plus I2 gives C6H6O6, two H+ and two I-.")
def orange_in_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    top = cup(see, 5, 0.9, 5.2, 4.2, 0.72, JUICE)
    for x, y, r in ((5, top - 0.55, 0.62), (5.6, top - 0.85, 0.42), (4.4, top - 0.9, 0.38), (5.05, top - 1.35, 0.35)):
        see.circle((x, y), r, color=None, fill=tint(IODINE, 0.35))
    drop(see, 5, 4.35, 0.16)
    syringe(see, 5, 5.2, 2.0, 0.42, 0.5, IODINE)
    do.path([(0, 0), (10, 0), (10, 9), (0, 9)], closed=True, color=None, fill=CLEAR)
    for y, prime, apart in ((6.6, "", False), (2.2, "'", True)):
        do.rounded_rect(1.3, y - 0.85, 4.1, y + 0.85, 0.5, color="ink", width=1.0, fill="#FDE7A8" if not prime else "white")
        do.label((2.7, y), r"\mathrm{V}" + prime, pos="center")
        for x in ((6.4, 7.75) if not apart else (6.0, 8.4)):
            do.circle((x, y), 0.7, color="ink", width=0.9, fill=IODINE if not apart else "#EADCF5")
            do.label((x, y), r"\mathrm{I}" if not apart else r"\mathrm{I^-}", pos="center", color="white" if not apart else "ink")
    do.arrow((5, 5.2), (5, 3.6), width=1.4)
    for y, t in ((7.4, r"\mathrm{C_6H_8O_6}"), (6.2, r"+\;\mathrm{I_2}"), (2.9, r"\mathrm{C_6H_6O_6}"), (1.7, r"+\;\mathrm{2\,H^+} + \mathrm{2\,I^-}")):
        symbols.label((5, y), t, pos="center")
    symbols.arrow((5, 5.3), (5, 3.8), width=1.1)
