"""F3, Chapter 12, fig:awt-opening. A glass of orange juice, a glass of tap water, and the atomic weight of hydrogen in each."""

from _f3_12 import HEAVY, JUICE, LIGHT, WATER, WEIGHT, tumbler, weight

from chb.figlib import FULL, figure


@figure("f3-12-opening", size=(FULL, 2.75), kind="drawing",
        alt="Two glasses side by side, one with orange juice and one with tap water. Under the juice stands the atomic weight "
            "of its hydrogen, 1.0079843, and under the tap water 1.0079791. The first five digits are equal, and the last "
            "three are in colour. Between the glasses is the box of hydrogen from the periodic table, with 1.0080.")
def opening(c):
    for x, colour, name, d, ink in ((2.6, JUICE, "orange juice", 16.2, HEAVY), (10.85, WATER, "tap water", -16.8, LIGHT)):
        tumbler(c, x, 2.35, 2.7, 3.6, colour)
        c.text((x, 6.45), name, pos="center")
        a = f"{weight(d):.7f}"
        assert a.startswith("1.0079")
        c.text((x, 1.65), "hydrogen in it", pos="center", color="muted")
        c.text((x + 0.28, 0.95), a[:6], pos="left", gap=0, size="Large")
        c.text((x + 0.14, 0.95), a[6:], pos="right", gap=0, size="Large", color=ink)
    x = 6.73
    c.rounded_rect(x - 1.25, 2.6, x + 1.25, 5.5, 0.08, width=1.0, fill="white")
    c.text((x - 1.05, 5.1), "1", pos="right", gap=0)
    c.text((x, 4.2), r"\textbf{H}", pos="center", size="LARGE")
    c.text((x, 3.05), WEIGHT["H"]["abridged"], pos="center", size="large")
    c.text((x, 1.65), "in the periodic table", pos="center", color="muted")
