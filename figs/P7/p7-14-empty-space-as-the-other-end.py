"""P7, Chapter 14, fig:abs-empty-space-as-the-other-end. Three views of one definition."""

from _p7 import STRUT, electron, liquid, page, plate, vessel
from _p7_14 import rung, say

from chb.figlib import FULL, figure


def glass(c, x):
    liquid(c, x, 0.9, x + 3.4, 3.4)
    vessel(c, x, 0.9, x + 3.4, 4.0)
    plate(c, x + 0.5, 1.3, x + 1.0, 5.2)


@figure("p7-14-empty-space-as-the-other-end", size=(FULL, 2.75), kind="three-views",
        alt="Three views. Left: a platinum plate in water and a ring just above the water, the place where the electron waits. Middle: an arrow leads an electron from the wire through the space to this place. "
            "Right: two levels, the electrons in the platinum and an electron at rest outside, 4.44 electronvolts apart.")
def views(c):
    page(c, FULL, 2.75)
    for x, t in ((2.2, "the two ends"), (6.55, "a way on paper"), (11.1, "two levels")):
        c.text((x, 6.45), STRUT + r"\textbf{" + t + "}")
    glass(c, 0.5)
    c.circle((2.9, 3.75), 0.16, dash="dashed", color="accent", width=1.0)
    say(c, (1.9, 5.45), "place of rest,", color="accent")
    say(c, (1.9, 5.0), "just outside", color="accent")
    c.arrow((2.9, 4.72), (2.9, 4.0), color="accent", width=0.8)
    c.text((2.2, 0.45), STRUT + "water, acid, hydrogen")
    glass(c, 4.85)
    electron(c, 5.6, 4.9)
    electron(c, 7.25, 3.75)
    c.curve([(5.75, 5.0), (6.6, 5.6), (7.2, 4.95), (7.25, 3.98)], width=1.3, color="accent", arrow="->")
    c.text((6.55, 0.45), STRUT + "nobody does it")
    rung(c, 9.5, 12.7, 1.6)
    rung(c, 9.5, 12.7, 5.0, dash="dashed")
    c.arrow((10.1, 1.6), (10.1, 5.0), both=True, color="accent", width=1.3)
    say(c, (10.1, 3.3), "4.44 eV", color="accent", gap=5)
    c.text((11.1, 5.35), STRUT + "at rest outside")
    c.text((11.1, 1.2), STRUT + "in the platinum")
