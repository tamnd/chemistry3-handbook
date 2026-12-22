"""P2, Chapter 6, fig:fas-summary-three-views. The chapter on one page: the switch, the steps, the law."""

import math

from _p2_06 import C3, IODIDE, IODINE, KERR, STARCH, VITC, iodide, iodine, vitamin

from chb.figlib import BACK, FULL, figure, tint

HEADS = (("what you see", "the switch"), ("what the particles do", "the steps"), ("what the symbols say", "the law"))


NOW = KERR["mean_s"][list(KERR["c0_mol_per_L"]).index(C3)]    # the mean of the measured times of the third mixture
assert round(NOW, 1) == 119.6


def arch(x0, x1, y, high):
    """A flat arch from (x0, y) to (x1, y)."""
    return [(x0 + (x1 - x0) * i / 40, y + high * math.sin(math.pi * i / 40)) for i in range(41)]


def glass(c, x, y, colour, k, words):
    c.path([(x, y + 3.4), (x, y), (x + 3.2, y), (x + 3.2, y + 3.4)], color=None, fill=tint(colour, k), closed=True,
           layer=BACK)
    c.segment((x, y + 3.4), (x + 3.2, y + 3.4), color="muted", width=0.5)
    c.path([(x - 0.12, y + 4.5), (x, y + 4.3), (x, y), (x + 3.2, y), (x + 3.2, y + 4.3), (x + 3.32, y + 4.5)],
           width=1.0)
    c.text((x + 3.7, y + 1.8), words, pos="right", gap=0)


@figure("p2-06-summary-three-views", size=(FULL, 3.0), kind="three-views",
        alt="Three columns. The switch: a clear glass before 120 seconds and a blue glass after it. The steps: a slow "
            "step makes iodine from two iodide ions, and a fast step gives the iodine to vitamin C and makes two iodide "
            "ions again. The law of 2019: the rate is k times the square of the iodide concentration, the time of the switch is "
            "c0 divided by k m0 squared, and k follows the equation of Arrhenius.")
def summary_three_views(c):
    for x, (view, topic) in zip((3.7, 13.0, 22.6), HEADS, strict=True):
        c.text((x, 14.6), view, color="muted")
        c.text((x, 13.4), topic)
    for x in (8.2, 17.9):
        c.segment((x, 0.2), (x, 14.9), color="light", width=0.6, layer=BACK)
    now = f"{NOW:.0f} s"
    glass(c, 0.4, 7.6, "muted", 0.92, "clear")
    glass(c, 0.4, 0.9, STARCH, 0.12, "blue")
    c.arrow((2.0, 6.9), (2.0, 5.7), width=0.9)
    c.text((2.4, 6.3), now, pos="right", gap=2)
    # the loop: iodide to iodine and back
    for dx in (-0.45, 0.45):
        iodide(c, (10.4 + dx, 6.6), r=0.36)
    iodine(c, (15.6, 6.6), r=0.42)
    c.text((10.4, 5.6), "iodide", color=IODIDE)
    c.text((15.6, 5.6), "iodine", color=IODINE)
    c.path(arch(10.6, 15.4, 7.6, 1.5), arrow="->", width=1.1)
    c.text((13.0, 9.3), "slow", pos="above", gap=2)
    c.path(arch(15.4, 10.6, 4.6, -1.5), arrow="->", width=1.1)
    c.text((13.0, 3.0), "fast", pos="below", gap=2)
    vitamin(c, (11.6, 1.1), r=0.45)
    c.text((12.3, 1.1), "vitamin C", pos="right", gap=0, color=VITC)
    for y, law, words in ((10.4, r"r = k\,[\mathrm{I^-}]^2", "the slow step, law of 2019"),
                          (6.6, r"t_\mathrm{s} = \frac{c_0}{k\,m_0^2}", "the time of the switch"),
                          (2.8, r"k = A\,e^{-E_\mathrm{a}/RT}", "warm is faster")):
        c.label((22.6, y), law, pos="center")
        c.text((22.6, y - 1.6), words, color="muted")
