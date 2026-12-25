"""I2, Chapter 9, fig:hsb-road. The stations of a constant from a bottle to this page, and what the fourth one changes."""

from _i2_09 import FIRST, HARD, METAL, STRUT, page, tint

from chb.figlib import FULL, figure

import math

AT = (("a bottle", "someone", "measures"), ("a paper", "with the", "conditions"), ("a collection", "three people", "judge"), ("a data file", "carried to", "$I = 0$"),
      ("this page", "two", "decimals"))


def davies(strength, squares):
    """The change of log K1 from no other ions to an ionic strength, by the formula of Davies. squares is the change of the sum of the squared charges."""
    root = math.sqrt(strength)
    return 0.51 * squares * (root / (1 + root) - 0.3 * strength)


@figure("i2-09-road-of-a-number", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Five boxes in a row with arrows: a bottle, a paper, a collection, a data file, this page. The fourth box is marked: there the number was carried to an ionic "
            "strength of zero. Below, a scale from 6 to 7.5 with two marks for aluminium with fluoride: about 6.4 at 0.1 mol per litre and 7.00 without other ions.")
def road(c):
    page(c, FULL, 2.05)
    w, gap = 2.3, 0.46
    for k, (head, one, two) in enumerate(AT):
        x, hot = 0.1 + k * (w + gap), k == 3
        c.rounded_rect(x, 3.1, x + w, 5.05, 0.1, color=HARD if hot else METAL, width=1.8 if hot else 0.9, fill=tint(HARD, 0.86) if hot else "white")
        c.text((x + w / 2, 4.65), STRUT + r"\textbf{" + head + "}", gap=0)
        c.text((x + w / 2, 4.0), STRUT + one, gap=0)
        c.text((x + w / 2, 3.55), STRUT + two, gap=0)
        if k:
            c.arrow((x - gap + 0.05, 4.07), (x - 0.05, 4.07), width=1.2)
    zero = FIRST["Al3+"]["F"]
    salt = zero + davies(0.1, 2 * 2 - 3 * 3 - 1)
    assert zero == 7.0 and round(salt, 1) == 6.4
    lo, hi, a, b = 6.0, 7.5, 4.3, 12.6
    at = lambda v: a + (b - a) * (v - lo) / (hi - lo)
    c.segment((a, 1.35), (b, 1.35), width=0.9)
    for v in (6.0, 6.5, 7.0, 7.5):
        c.segment((at(v), 1.35), (at(v), 1.27), width=0.9)
        c.text((at(v), 1.02), f"{v:.1f}", gap=0, size="footnotesize", tick=True)
    c.text((0.1, 1.55), STRUT + "aluminium(III), fluoride:", pos="right", gap=0)
    c.label((0.1, 1.05), r"\log K_1", pos="right", gap=0)
    c.circle((at(salt), 1.35), 0.1, fill="white", width=1.3)
    c.circle((at(zero), 1.35), 0.1, fill=HARD, color=HARD, width=1.3)
    c.arrow((at(salt) + 0.18, 1.62), (at(zero) - 0.18, 1.62), color=HARD, width=1.2)
    c.text((at(salt), 2.3), STRUT + "0.1 mol/L of", gap=0)
    c.text((at(salt), 1.93), STRUT + "other ions", gap=0)
    c.text((at(zero), 2.3), STRUT + "no other", gap=0, color=HARD)
    c.text((at(zero), 1.93), STRUT + "ions", gap=0, color=HARD)
    c.text((at(salt), 0.5), STRUT + "about 6.4", gap=0)
    c.text((at(zero), 0.5), STRUT + "7.00", gap=0, color=HARD)
