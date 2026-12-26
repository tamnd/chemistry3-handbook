"""S15, Chapter 1, fig:gra-units-lead. Two sums in words, with numbers and with units."""

from _s15 import ONE, TWO, page

from chb.figlib import FULL, figure, tint

assert round(10 * 2.70, 1) == 27.0 and round(27.0 / 2.70) == 10


@figure("s15-01-units-lead", size=(FULL, 2.35), kind="drawing",
        alt="Two columns. From volume to mass: mass is volume times density, 10 cm3 times 2.70 g per cm3 is 27.0 g, and cm3 cancels. From mass to volume: volume is mass divided by density, "
            "27.0 g divided by 2.70 g per cm3 is 10 cm3, and g cancels.")
def sums(c):
    page(c, FULL, 2.35)
    for x, colour, head, words, numbers in (
        (3.45, ONE, "from volume to mass", "mass = volume times density", r"10\ \text{cm}^3 \times 2.70\ \tfrac{\text{g}}{\text{cm}^3} = 27.0\ \text{g}"),
        (10.0, TWO, "from mass to volume", "volume = mass divided by density", r"\frac{27.0\ \text{g}}{2.70\ \text{g/cm}^3} = 10\ \text{cm}^3"),
    ):
        c.rounded_rect(x - 3.15, 0.15, x + 3.15, 5.8, 0.12, width=0.9, color=colour, fill=tint(colour, 0.95))
        c.text((x, 5.4), head, color=colour)
        c.text((x, 4.55), words)
        c.label((x, 3.1), numbers, pos="center")
        c.text((x, 1.95), "units only:", color="mutedtext", size="footnotesize")
    # the units, with a stroke through the pair that cancels
    y = 1.1
    c.label((2.15, y), r"\text{cm}^3", pos="center")
    c.label((2.80, y), r"\times", pos="center")
    c.label((3.55, y + 0.28), r"\text{g}", pos="center")
    c.label((3.55, y - 0.3), r"\text{cm}^3", pos="center")
    c.segment((3.20, y), (3.90, y), width=0.7)
    c.label((4.80, y), r"=\ \text{g}", pos="center")
    for u, v in ((2.15, y), (3.55, y - 0.3)):
        c.segment((u - 0.35, v - 0.14), (u + 0.35, v + 0.16), color=ONE, width=1.3)
    c.label((9.10, y + 0.28), r"\text{g}", pos="center")
    c.label((9.10, y - 0.3), r"\text{g}/\text{cm}^3", pos="center")
    c.segment((8.50, y), (9.70, y), width=0.7)
    c.label((10.80, y), r"=\ \text{cm}^3", pos="center")
    for u, v in ((9.10, y + 0.28), (8.74, y - 0.33)):
        c.segment((u - 0.2, v - 0.14), (u + 0.2, v + 0.16), color=TWO, width=1.3)
