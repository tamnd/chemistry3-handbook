"""P1, Chapter 3, fig:lim-more-than-hundred. Wet and dry crystals against the promise."""

from _p1_03 import MARK, WATER, bar, molar

from chb.figlib import FULL, figure, tint

PROMISED = 2.00 / molar("C7H6O3") * molar("C9H8O4")
WET, DRY = 2.90, 2.35
assert round(100 * WET / PROMISED) == 111 and round(100 * DRY / PROMISED) == 90 and round(WET - DRY, 2) == 0.55

ALT = ("Two bars and a line at the promise of 2.61 g. The wet crystals weigh 2.90 g, 111 percent: 2.35 g of aspirin and "
       "0.55 g of water. The dry crystals weigh 2.35 g, 90 percent.")


@figure("p1-03-more-than-hundred", size=(FULL, 1.75), alt=ALT, kind="graph")
def more_than_hundred(c):
    k, x0 = 3.3, 1.6
    for y, name, water, words in ((1.4, "wet", WET - DRY, "2.90 g, or 111 \\%"), (0, "dry", 0, "2.35 g, or 90 \\%")):
        c.text((0, y + 0.45), name, pos="right", gap=0)
        bar(c, x0, y, x0 + k * DRY, y + 0.9, width=0.9, color=MARK, fill=tint(MARK, 0.6))
        c.text((x0 + k * DRY / 2, y + 0.45), "aspirin")
        if water:
            bar(c, x0 + k * DRY, y, x0 + k * WET, y + 0.9, width=0.9, color=WATER, fill=tint(WATER, 0.55))
            c.text((x0 + k * WET + 0.25, y + 0.05), "0.55 g is water", color=WATER, pos="right", gap=0)
        c.text((x0 + k * WET + 0.25, y + 0.45), words, pos="right", gap=0)
    c.segment((x0 + k * PROMISED, -0.25), (x0 + k * PROMISED, 2.6), width=1.2, dash="dashed")
    c.text((x0 + k * PROMISED, 2.8), "the promise, 2.61 g")
