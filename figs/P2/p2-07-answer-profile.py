"""P2, Chapter 7, fig:cat-answer-profile. Dinitrogen monoxide falls apart in the gas and on gold, with one pair of ends."""

from _p2_07 import MARK, N2O_END, N2O_GAS, N2O_GOLD, PEROXIDE

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

BACK_GAS, BACK_GOLD = N2O_GAS - N2O_END, N2O_GOLD - N2O_END
assert (BACK_GAS, BACK_GOLD) == (327, 203)


@figure("p2-07-answer-profile", size=(WIDE, 2.7), kind="energy-profile",
        alt="An energy profile for one mole of dinitrogen monoxide with two hills between one start and one end. In the gas the hill is "
            "245 kilojoule per mole high from the left and 327 from the right. On gold it is 121 from the left and 203 from the right.")
def answer_profile(c):
    kw = {"height": 5.4, "step": 4.2, "half": 1.1, "low": N2O_END, "high": N2O_GAS}
    p = ch.profile(c, (0, N2O_GAS, N2O_END), source="hinshelwood1929, wagman1968", color=PEROXIDE, **kw)
    q = ch.profile(c, (0, N2O_GOLD, N2O_END), axes=False, color=MARK, dash="dashed", **kw)
    c.text(p.at(1), "in the gas", pos="above", color=PEROXIDE, gap=4)
    c.text(q.at(1), "on gold", pos="below", color=MARK, gap=22)
    c.label(p.at(0), r"\mathrm{N_2O}", pos="above", gap=4)
    c.label(p.at(2), r"\mathrm{N_2 + \tfrac{1}{2}\,O_2}", pos="below", gap=4)
    (xa, y0), (xm, y1), (xb, y2), yg = p.at(0), p.at(1), p.at(2), q.at(1)[1]
    for y, x0, x1 in ((y1, xm, xb + 1.1), (yg, xm, xb + 0.4), (y1, xa + 0.6, xm), (yg, xa + 1.2, xm)):
        c.segment((x0, y), (x1, y), color="muted", width=0.5, dash="dotted")
    for x, low, high, colour, words, pos in ((xa + 0.7, y0, y1, PEROXIDE, "245", "left"), (xa + 1.35, y0, yg, MARK, "121", "right"),
                                             (xb + 1.0, y2, y1, PEROXIDE, str(BACK_GAS), "right"),
                                             (xb + 0.3, y2, yg, MARK, str(BACK_GOLD), "left")):
        c.segment((x, low), (x, high), color=colour, width=0.9)
        for y, s in ((low, 1), (high, -1)):
            c.path([(x - 0.09, y + 0.2 * s), (x, y), (x + 0.09, y + 0.2 * s)], color=colour, width=0.9)
        at = low + 0.62 * (high - low) if colour == PEROXIDE else low + 0.72 * (high - low)
        c.text((x, at), words, pos=pos, color=colour, gap=4)
