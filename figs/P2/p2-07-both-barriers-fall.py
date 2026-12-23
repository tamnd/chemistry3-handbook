"""P2, Chapter 7, fig:cat-both-barriers-fall. Hydrogen iodide: seen from both ends, the hill gets lower by the same height."""

from _p2_07 import HI_BACK, HI_FORTH, HI_GOLD, MARK, PEROXIDE

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

END = round(HI_FORTH) - round(HI_BACK)                 # kJ/mol, from the two barriers without a catalyst
LOWER = round(HI_BACK) - round(HI_GOLD)
TOP, GOLD = round(HI_FORTH), round(HI_FORTH) - LOWER
assert (END, LOWER, TOP, GOLD) == (-17, 79, 167, 88) and GOLD - END == 105


@figure("p2-07-both-barriers-fall", size=(FULL, 3.2), kind="energy-profile",
        alt="An energy profile. Hydrogen and iodine lie at zero, hydrogen iodide 17 kilojoule per mole lower. The hill without a "
            "catalyst is 167 high from the left and 184 from the right. The hill on gold is 88 from the left and 105 from the "
            "right. From both sides it is 79 lower.")
def both_barriers_fall(c):
    kw = {"height": 5.6, "step": 4.2, "half": 1.1, "low": END, "high": TOP}
    p = ch.profile(c, (0, TOP, END), source="hinshelwood1929", color=PEROXIDE, **kw)
    q = ch.profile(c, (0, GOLD, END), axes=False, color=MARK, dash="dashed", **kw)
    c.text(p.at(1), "in the gas", pos="above", color=PEROXIDE, gap=4)
    c.text(q.at(1), "on gold", pos="below", color=MARK, gap=18)
    c.label(p.at(0), r"\mathrm{H_2 + I_2}", pos="above", gap=4)
    c.label(p.at(2), r"\mathrm{2\,HI}", pos="below", gap=4)
    (xa, y0), (xm, y1), (xb, y2), yg = p.at(0), p.at(1), p.at(2), q.at(1)[1]
    for y, x0, x1 in ((y1, xm, xb + 1.1), (yg, xm, xb + 0.4), (y1, xa + 0.6, xm), (yg, xa + 1.2, xm)):
        c.segment((x0, y), (x1, y), color="muted", width=0.5, dash="dotted")
    for x, low, high, colour, words, pos in ((xa + 0.7, y0, y1, PEROXIDE, "167", "left"), (xa + 1.35, y0, yg, MARK, "88", "right"),
                                             (xb + 1.0, y2, y1, PEROXIDE, "184", "right"), (xb + 0.3, y2, yg, MARK, "105", "left")):
        c.segment((x, low), (x, high), color=colour, width=0.9)
        for y, s in ((low, 1), (high, -1)):
            c.path([(x - 0.09, y + 0.2 * s), (x, y), (x + 0.09, y + 0.2 * s)], color=colour, width=0.9)
        at = low + 0.62 * (high - low) if colour == PEROXIDE else low + 0.72 * (high - low)
        c.text((x, at), words, pos=pos, color=colour, gap=4)
