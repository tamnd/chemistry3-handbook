"""A1, Chapter 6, fig:act-opening. A litre of thin buffer on a meter, before and after a teaspoon of salt."""

from _a1_06 import GREY, PKA, STRUT, W, beaker, davies, meter, page, probe, step

from chb.figlib import FULL, figure

K2 = round(PKA["phosphoric acid"][1], 2)
BEFORE, AFTER = K2 - 3 * step(0.004), K2 - 3 * step(0.104)
assert f"{BEFORE:.2f} {AFTER:.2f}" == "7.11 6.88" and davies(1, 0) == 1


@figure("a1-06-opening-salt-and-meter", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two beakers with the same clear liquid. The meter in the left one shows pH 7.11. A teaspoon of table salt, 5.8 g, goes into the liquid, and "
            "the meter in the right one shows pH 6.88.")
def opening(c):
    page(c, FULL, 2.55)
    for x, ph, foot in ((2.6, BEFORE, "one litre of a thin buffer"), (10.86, AFTER, "the same litre with salt")):
        beaker(c, x, 0.75, 3.1, 3.5, 0.78)
        probe(c, x - 0.75, 4.75, 1.35)
        c.path([(x - 0.75, 4.75), (x - 0.75, 5.15), (x, 5.15), (x, 5.3)], color="ink", width=1.0)
        meter(c, x, 5.75, f"pH {ph:.2f}")
        c.text((x, 0.32), STRUT + foot, color="mutedtext")
    c.arrow((4.75, 2.5), (8.7, 2.5), color="ink", width=1.3)
    # The spoon with its heap of salt.
    c.path([(6.95, 3.62), (8.9, 4.3)], color=GREY, width=3.2)
    c.polygon([(5.75, 3.62), (5.95, 3.36), (6.45, 3.24), (6.9, 3.4), (7.05, 3.64)], fill="#CBD5E1", color="ink", width=0.9)
    c.polygon([(5.85, 3.63), (6.15, 3.9), (6.45, 4.02), (6.75, 3.88), (6.98, 3.64)], fill="white", color=GREY, width=0.8)
    for dx, dy in ((0.1, 0.0), (-0.15, 0.02), (0.25, 0.08), (0.0, 0.18), (-0.3, -0.05), (0.38, -0.04)):
        x, y = 6.42 + dx, 3.72 + dy
        c.path([(x - 0.04, y - 0.04), (x + 0.04, y - 0.04), (x + 0.04, y + 0.04), (x - 0.04, y + 0.04)], closed=True, color=GREY, width=0.5)
    c.text((6.73, 2.05), STRUT + "5.8 g of table salt")
    c.text((6.73, 1.6), STRUT + "no acid, no base", color="mutedtext")
