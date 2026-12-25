"""P7, Chapter 13, fig:pwr-safe-window. The window of a lithium-ion cell with an oxide."""

from _p7_13 import BACK, STRUT, box, page, tint

from chb.figlib import FULL, MARK, figure

HOT, GOOD, COLD = "#C2410C", "#0F766E", "#1D4ED8"


@figure("p7-13-safe-window", size=(FULL, 2.8), kind="drawing",
        alt="A standing scale of volts with three fields. Above 4.2 volts: lithium lands as metal, the oxide falls apart, heat. From 3 to 4.2 volts: ions commute, there and back. Below 3 volts: the oxide turns into other solids, no way back. The electronics cut at both borders.")
def window(c):
    page(c, FULL, 2.8)
    x0, x1 = 2.2, 10.0
    for a, b, colour, lines in ((4.75, 6.6, HOT, ("lithium lands as metal,", "the oxide falls apart, heat")), (2.35, 4.75, GOOD, ("ions commute,", "there and back")), (0.5, 2.35, COLD, ("the oxide turns into other solids,", "no way back"))):
        box(c, x0, a, x1, b, colour=None, fill=tint(colour, 0.82), layer=BACK)
        for k, words in enumerate(lines):
            c.text(((x0 + x1) / 2, (a + b) / 2 + 0.26 - 0.52 * k), STRUT + words)
    c.arrow((x0, 0.5), (x0, 6.9), width=1.0)
    for y, words in ((4.75, "4.2 V"), (2.35, "3 V")):
        c.segment((x0 - 0.12, y), (x1, y), width=1.2, layer=MARK)
        c.text((x0 - 0.12, y), STRUT + words, pos="left", gap=3)
        c.segment((x1, y), (10.6, 3.55 + (0.3 if y > 3 else -0.3)), width=0.6, color="muted")
    c.text((10.7, 3.8), STRUT + "here the", pos="right", gap=0)
    c.text((10.7, 3.3), STRUT + "electronics cut", pos="right", gap=0)
