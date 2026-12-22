"""F1, Chapter 1, fig:uni-three-heads. Three heads of a column with the same number; the last one can be read in two ways."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint


@figure("f1-01-three-heads", size=(FULL, 1.9), panels=3, kind="drawing",
        alt="Three small tables with the number 2.296. The head of a is ten to the nine D over square metres per second: the power stands "
            "with D. The head of b is D over ten to the minus nine square metres per second: the power stands with the unit. The head of "
            "c is D, then in brackets times ten to the nine square metres per second: two arrows with a question mark go from the "
            "power to D and to the unit.")
def three_heads(first, second, third):
    for c in (first, second, third):
        c.fixed = 1.0
        c.view(0, 4.0, -0.85, 3.2)
        c.polygon([(0, 0), (3.95, 0), (3.95, 3.0), (0, 3.0)], fill="#F6F4EE", color="muted", width=0.7)
        c.segment((0.15, 1.05), (3.8, 1.05), color="ink", width=0.9)
        c.text((1.97, 0.5), "2.296", pos="center", color=NUMBER)
    first.polygon([(1.2, 2.15), (3.0, 2.15), (3.0, 2.85), (1.2, 2.85)], fill=tint(WHOLE, 0.8), color="none", width=0)
    first.text((1.97, 2.5), "$10^{9}\\,D$", pos="center", color=WHOLE)
    first.segment((0.9, 2.05), (3.3, 2.05), color="ink", width=0.9)
    first.text((1.97, 1.62), "m²/s", pos="center", color=UNIT)
    first.text((1.97, -0.55), "with the quantity", pos="center", color=WHOLE)
    second.text((1.97, 2.5), "$D$", pos="center", color=WHOLE)
    second.segment((0.7, 2.05), (3.5, 2.05), color="ink", width=0.9)
    second.polygon([(0.75, 1.27), (3.45, 1.27), (3.45, 1.95), (0.75, 1.95)], fill=tint(UNIT, 0.8), color="none", width=0)
    second.text((1.97, 1.62), "$10^{-9}$ m²/s", pos="center", color=UNIT)
    second.text((1.97, -0.55), "with the unit", pos="center", color=UNIT)
    third.text((0.75, 1.75), "$D$", pos="center", color=WHOLE)
    third.text((2.2, 1.75), "($\\times10^{9}$", pos="center")
    third.text((3.3, 1.75), "m²/s)", pos="center", color=UNIT)
    third.arrow((1.97, 2.2), (0.85, 2.2), color=WHOLE, width=1.2)
    third.arrow((2.3, 2.2), (3.5, 2.2), color=UNIT, width=1.2)
    third.text((2.2, 2.6), "?", pos="center")
    third.text((1.97, -0.55), "with which?", pos="center")
