"""F1, Chapter 5, fig:are-piston-steps. A gas grows from 10 L to 20 L in one step and in two."""

from _f1_05 import AREA, GAP, isotherm

from chb.figlib import BACK, FULL, figure, tint

GAS = "#8FB8D6"


def cylinder(c, x, volume):
    """The cylinder with its left wall at x: gas, piston and the weight that the gas carries."""
    w, y = 1.9, 0.15 * volume
    c.polygon([(x, 0), (x + w, 0), (x + w, y), (x, y)], fill=tint(GAS, 0.6), color="none", width=0, layer=BACK)
    c.path([(x, 3.6), (x, 0), (x + w, 0), (x + w, 3.6)], width=1.1)
    c.polygon([(x + 0.04, y), (x + w - 0.04, y), (x + w - 0.04, y + 0.14), (x + 0.04, y + 0.14)], fill="muted", color="ink", width=0.7)
    top = y + 0.14 + 0.5 * isotherm(volume)
    c.polygon([(x + 0.3, y + 0.14), (x + w - 0.3, y + 0.14), (x + w - 0.3, top), (x + 0.3, top)], fill=tint(GAP, 0.55), color=GAP, width=0.9)
    c.text((x + w / 2, y / 2), f"{volume} L", pos="center")
    c.text((x + w / 2, -0.4), f"{isotherm(volume):.2f} bar", pos="center", color=GAP)


@figure("f1-05-piston-steps", size=(FULL, 2.0), kind="drawing",
        alt="Two ways from 10 to 20 litres. On the left in one step: the cylinder with 10 litres carries a high weight for 2.48 "
            "bar, and the next one with 20 litres a weight half as high, for 1.24 bar. The gas has done 1239 joules. On the right "
            "in two steps, by way of 15 litres and 1.65 bar: 826 joules and 620 joules, together 1446.")
def piston_steps(c):
    first, second = isotherm(15) * 5 * 100, isotherm(20) * 5 * 100
    assert (round(first), round(second), round(first + second)) == (826, 620, 1446)
    for x, volume in ((0.0, 10), (3.3, 20), (6.8, 10), (10.1, 15), (13.4, 20)):
        cylinder(c, x, volume)
    for x, words in ((1.95, f"{isotherm(20) * 1000:.0f} J"), (8.75, f"{first:.0f} J"), (12.05, f"{second:.0f} J")):
        c.arrow((x + 0.12, 0.75), (x + 1.18, 0.75), color=AREA, width=1.8)
        c.text((x + 0.65, 1.2), words, pos="center", color=AREA)
    c.text((2.6, 4.15), "in one step", pos="center")
    c.text((11.05, 4.15), "in two steps", pos="center")
    c.segment((6.0, -0.5), (6.0, 4.3), color="muted", width=0.7, dash="dashed")
