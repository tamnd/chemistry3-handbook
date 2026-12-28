"""T4, Chapter 10, fig:ole-chlorine-goes-round. The balanced plant for vinyl chloride, in tonnes for one tonne of product."""

from _t4_10 import CHLOR, FULL, GOOD, LINE, MASS, METAL, OXY, PLANT, ROUND, arrow, dotted_box, figure, page, says, unit, words

H = 3.45


@figure("t4-10-chlorine-goes-round", size=(FULL, H), kind="drawing",
        alt="A flow sheet. Ethene splits into two halves of 0.22 tonnes. The upper half meets 0.57 tonnes of chlorine, the lower half meets oxygen and the "
            "hydrogen chloride that comes back. Both give dichloroethane, which splits into 1 tonne of vinyl chloride and 0.58 tonnes of hydrogen chloride. "
            "Water leaves, 0.14 tonnes.")
def views(c):
    page(c, FULL, H)
    dotted_box(c, 3.0, 1.0, 11.0, 7.45)
    up = unit(c, 4.75, 5.9, ["fresh", "chlorine"], colour=CHLOR, strong=True)
    low = unit(c, 4.75, 2.9, ["the one that", "comes back"], colour=ROUND, strong=True, w=2.5)
    split = unit(c, 9.3, 4.4, ["heat takes", "HCl away"], colour=MASS, strong=True)
    half = PLANT["ethene"] / 2
    arrow(c, [(0.35, 4.4), (2.55, 4.4)], colour=GOOD, width=1.8)
    words(c, 1.35, 4.95, ["ethene", f"{PLANT['ethene']:.2f} t"], colour=GOOD)
    arrow(c, [(2.55, 4.4), (2.55, 5.65), (up[0] - 1.15, 5.65)], colour=GOOD, width=1.4)
    arrow(c, [(2.55, 4.4), (2.55, 2.9), (low[0] - 1.25, 2.9)], colour=GOOD, width=1.4)
    words(c, 3.85, 4.4, ["half and half", f"{half:.2f} t each"], pos="right", colour=GOOD)
    arrow(c, [(4.75, 8.05), (4.75, 6.45)], colour=CHLOR, width=1.8)
    words(c, 4.95, 7.85, f"chlorine {PLANT['chlorine']:.2f} t", pos="right", colour=CHLOR)
    arrow(c, [(3.95, 0.55), (3.95, 2.35)], colour=OXY, width=1.4)
    words(c, 3.8, 0.55, f"oxygen {PLANT['oxygen']:.2f} t", pos="left", colour=OXY)
    arrow(c, [(5.3, 2.35), (5.3, 0.5)], colour=METAL, width=1.4)
    words(c, 5.5, 0.55, f"water {PLANT['water']:.2f} t", pos="right", colour=METAL)
    arrow(c, [(5.9, 5.9), (8.9, 5.9), (8.9, 4.95)], colour=MASS)
    words(c, 7.4, 6.25, "dichloroethane", colour=MASS)
    arrow(c, [(6.0, 3.2), (7.1, 3.2), (7.1, 4.4), (8.15, 4.4)], colour=MASS)
    arrow(c, [(9.6, 3.85), (9.6, 2.1), (6.35, 2.1), (6.35, 2.55), (6.0, 2.55)], colour=ROUND, width=1.8)
    words(c, 8.0, 1.65, f"hydrogen chloride {PLANT['returned']:.2f} t", colour=ROUND)
    arrow(c, [(10.45, 4.4), (12.9, 4.4)], colour=GOOD, width=1.8)
    words(c, 12.15, 4.95, ["vinyl", "chloride 1 t"], colour=GOOD)
    says(c, 13.2, 0.55, "computed")
    assert LINE
