"""F4, Chapter 7, fig:arr-three-views. Vinegar in three views, with the double arrow in the third one."""

import math

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

WHOLE, SPLIT = 19, 1
CONC, KA = 0.83, 10**-4.76                 # 5 g of the acid in 100 mL; the pKa of iupac2026
SHARE = KA / 2 / CONC * (math.sqrt(1 + 4 * CONC / KA) - 1)
assert round(1 / SHARE) == 219 and round(50 / 60.05, 2) == CONC
# The heavy atoms of acetic acid in the plane, and the hydrogen atom that can leave.
BODY = [("C", 0, 0), ("C", 0.72, 0.28), ("O", 0.80, 1.05), ("O", 1.40, -0.12), ("H", -0.35, 0.58), ("H", -0.65, -0.18), ("H", 0.12, -0.67)]
SHAPES = {"CH3COOH": [*BODY, ("H", 2.02, 0.16)], "CH3COO-": BODY}
LEFT, RIGHT = {"CH3COOH": 1, "H2O": 1}, {"CH3COO-": 1, "H3O+": 1}


@figure("f4-07-three-views-acetic", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of vinegar. What you see: a bottle with a clear liquid. What the particles do: 19 whole molecules of "
            "acetic acid, one acetate ion and one H3O+ ion. What the symbols say: CH3COOH and H2O, two half arrows with the "
            "lower one longer, CH3COO minus and H3O plus.")
def three_views_acetic(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    ch.conserved(LEFT, RIGHT)
    # a bottle, half full
    glass = [(3.0, 0.7), (7.0, 0.7), (7.0, 6.0), (5.9, 7.4), (5.9, 8.7), (4.1, 8.7), (4.1, 7.4), (3.0, 6.0)]
    see.polygon([(3.0, 0.7), (7.0, 0.7), (7.0, 5.4), (3.0, 5.4)], fill=tint("#B45309", 0.9), color=None)
    see.segment((3.0, 5.4), (7.0, 5.4), color="muted", width=0.6)
    see.path(glass, closed=True, width=1.0)
    see.polygon([(4.0, 8.7), (6.0, 8.7), (6.0, 9.4), (4.0, 9.4)], fill="light", width=0.8)
    see.polygon([(3.0, 2.0), (7.0, 2.0), (7.0, 4.4), (3.0, 4.4)], fill="white", color="muted", width=0.6)
    see.text((5.0, 3.55), "vinegar")
    see.text((5.0, 2.65), "5\\% acid")
    v = ch.Vessel((0.45, 0.45, 9.55, 9.55))
    ch.fill(do, v, {"CH3COOH": WHOLE, "CH3COO-": SPLIT, "H3O+": SPLIT}, r=0.28, seed=11, shapes=SHAPES, gap=0.03)
    for s, x, y in v.places:
        if s != "CH3COOH":
            do.circle((x, y), 0.9, color="accent", width=1.0)
    symbols.label((5, 7.6), ch.terms(LEFT), pos="center")
    lo, hi, y = 2.6, 7.4, 5.2
    symbols.path([(3.9, y + 0.2), (6.1, y + 0.2), (5.7, y + 0.5)], width=0.8)
    symbols.path([(hi, y - 0.2), (lo, y - 0.2), (lo + 0.4, y - 0.5)], width=0.8)
    symbols.label((5, 2.9), ch.terms(RIGHT), pos="center")
