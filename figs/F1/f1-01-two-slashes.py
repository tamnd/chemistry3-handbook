"""F1, Chapter 1, fig:uni-two-slashes. p/(RT) with and without parentheses, as a machine reads it."""

from _f1_01 import R, UNIT, WHOLE

from chb.figlib import FULL, figure, tint

P, T = 1e5, 298.15
assert round(P / 8.314 * T, -4) == 3590000 and round(P / (R * T), 1) == 40.3 and round(T * T) == 88893


def panel(c, keys, top, low, result, colour):
    c.fixed = 1.0
    c.polygon([(0, 2.5), (6.3, 2.5), (6.3, 3.3), (0, 3.3)], fill="#F6F4EE", color="muted", width=0.7)
    c.text((0.2, 2.9), keys, pos="right", gap=0)
    c.text((1.7, 1.55), top, pos="center")
    c.segment((0.1, 1.15), (3.3, 1.15), color="ink", width=1.0)
    c.text((1.7, 0.72), low, pos="center")
    c.polygon([(3.7, 0.72), (6.3, 0.72), (6.3, 1.58), (3.7, 1.58)], fill=tint(colour, 0.85), color="none", width=0)
    c.text((5.0, 1.15), result, pos="center", color=colour)


@figure("f1-01-two-slashes", size=(FULL, 1.75), panels=2, kind="drawing",
        alt="Two panels. In the first the keys are 100000 divided by 8.314 times 298.15. The fraction has 298.15 on top, and the result is "
            "3,586,000. In the second the product 8.314 times 298.15 is in parentheses. It stands below the line, and the result is 40.3.")
def two_slashes(wrong, right):
    panel(wrong, r"100000 / 8.314 $\times$ 298.15", r"100000 $\times$ 298.15", "8.314", "3,586,000", UNIT)
    panel(right, r"100000 / (8.314 $\times$ 298.15)", "100000", r"8.314 $\times$ 298.15", "40.3", WHOLE)
