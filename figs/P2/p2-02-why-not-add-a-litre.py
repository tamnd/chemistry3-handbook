"""P2, Chapter 2, fig:sol-why-not-add-a-litre. One mole of sugar with a litre of water, and made up to a litre."""

from _p2_02 import MARK, glass, tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

# Critical Data Tables 2018, page 165: the volume of syrup from one volume of water at 25 and 26 percent of sugar.
M, RHO = 342.30, 998.2
share = 100 * M / (M + RHO)
LITRES = 1.206 + (share - 25) * (1.217 - 1.206)
assert round(LITRES, 2) == 1.21 and round(1 / LITRES, 2) == 0.83
TOP, H = 1.4, 6.0


@figure("p2-02-why-not-add-a-litre", size=(FULL, 2.45), panels=2, kind="drawing",
        alt="Two measuring jugs with lines at 0.5 and 1.0 litre. In the left jug the solution stands at 1.21 litres, "
            "over the line of one litre. In the right jug it stands at the line of one litre.")
def why_not_add_a_litre(*panels):
    texts = (("342 g of sugar + 1 L of water", LITRES, "0.83 mol/L"), ("342 g of sugar, filled up to 1 L", 1.0, "1.00 mol/L"))
    for c, (words, litres, strength) in zip(panels, texts, strict=True):
        glass(c, 0, 0, 4.4, H, litres / TOP, fill=tint("#C9862B", 0.72))
        for v in (0.5, 1.0):
            c.segment((0, v / TOP * H), (0.9, v / TOP * H), width=0.9)
            c.text((-0.25, v / TOP * H), f"{v:.1f} L", pos="left", gap=0)
        y = litres / TOP * H
        c.arrow((6.0, y), (4.6, y), color=MARK, width=1.0)
        c.text((6.1, y), f"{litres:.2f} L", pos="right", gap=0, color=MARK)
        c.text((2.2, 2.9), strength)
        c.text((2.2, -0.75), words)
        c.view(-2.6, 8.4, -1.3, 6.5)
