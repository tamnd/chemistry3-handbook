"""O2, Chapter 4, fig:gri-water-wins. One methyl reagent between two partners: the depths are from data/O2/calculated-gri, the two passes are only drawn."""

from _o2 import CENTRE, IN, page
from _o2_04 import hill, say
from _o2_04_data import change, tens

from chb.figlib import FULL, figure

H = 3.3
LONG = 0.0165                                 # cm for each kJ/mol
WATER = change(("methylmagnesium-bromide", "water"), ("methane", "magnesium-hydroxide-bromide"))
ACETONE = change(("methylmagnesium-bromide", "acetone"), ("tert-butoxy-magnesium-bromide",))


@figure("o2-04-water-wins", size=(FULL, H), kind="energy-profile",
        alt=f"A level in the middle holds the methyl reagent. To the left a low pass leads down to methane, {tens(WATER)} kilojoules per mole deep, the way of water. To the right a higher pass leads down "
            f"to the alkoxide of an alcohol, {tens(ACETONE)} kilojoules per mole deep, the way of acetone. The passes are drawn without a number.")
def wins(c):
    page(c, FULL, H)
    x0, y0 = 6.73, 5.6
    left, right = y0 + LONG * WATER, y0 + LONG * ACETONE
    c.arrow((0.35, 0.9), (0.35, 8.0), color="ink", width=0.9)
    c.label((0.5, 7.9), "E", pos="right", gap=1)
    c.curve(hill((x0 - 0.75, y0), (2.9, left), y0 + 0.45, at=0.4), color=IN, width=1.7)
    c.curve(hill((x0 + 0.75, y0), (10.6, right), y0 + 1.65, at=0.4), color=CENTRE, width=1.7)
    c.segment((x0 - 0.75, y0), (x0 + 0.75, y0), color="ink", width=1.7)
    c.segment((1.5, left), (2.9, left), color=IN, width=1.7)
    c.segment((10.6, right), (12.0, right), color=CENTRE, width=1.7)
    c.label((x0, y0 - 0.35), r"\mathrm{CH_3{-}MgBr}", pos="center")
    c.segment((1.2, y0), (x0 - 0.8, y0), color="light", width=0.7, dash="dashed")
    c.segment((x0 + 0.8, y0), (12.4, y0), color="light", width=0.7, dash="dashed")
    for x, y, value, colour in ((1.75, left, WATER, IN), (11.75, right, ACETONE, CENTRE)):
        c.arrow((x, y0), (x, y + 0.08), color=colour, width=0.9)
        side = "right" if x < 6 else "left"
        say(c, x + (0.12 if x < 6 else -0.12), (y0 + y) / 2, f"{tens(value)} kJ/mol", colour, side)
    say(c, x0 - 2.0, y0 + 1.35, "with water: a low pass", IN)
    say(c, x0 + 2.9, y0 + 2.2, "with acetone: a higher pass", CENTRE)
    c.label((2.2, left - 0.4), r"\mathrm{CH_4 + HO{-}MgBr}", pos="center")
    c.label((11.3, right - 0.4), r"\mathrm{(CH_3)_3C{-}O{-}MgBr}", pos="center")
