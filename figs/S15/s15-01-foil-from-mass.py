"""S15, Chapter 1, fig:gra-foil-from-mass. From the mass of a foil to its thickness."""

from _s15 import MARK, TWO, page, pocket_scale

from chb.figlib import FULL, figure, tint

MASS, RHO, AREA = 0.43, 2.70, 100                  # g, g/cm3, cm2
volume = MASS / RHO
assert round(volume, 2) == 0.16 and round(volume / AREA, 4) == 0.0016
FOIL = "#8A9099"


@figure("s15-01-foil-from-mass", size=(FULL, 2.2), kind="drawing",
        alt="Three steps with arrows. A square foil of 10 cm by 10 cm on a scale: 0.43 g. Divide by 2.70 g/cm3: a volume of 0.16 cm3. Divide by 100 cm2: a flat box with the area 100 cm2 and the thickness 0.0016 cm.")
def steps(c):
    page(c, FULL, 2.2)
    top = pocket_scale(c, 1.95, 1.0, "0.43 g", 2.7)
    c.path([(0.7, top + 0.1), (2.6, top + 0.1), (3.3, top + 1.3), (1.4, top + 1.3)], closed=True, width=0.9, fill=tint(FOIL, 0.7))
    c.text((2.0, top + 0.7), "foil", size="footnotesize")
    c.text((2.0, top + 1.7), "10 cm by 10 cm")
    a = 0.75                                        # a cube with the volume 0.16 cm3 has an edge of 0.54 cm: drawn larger
    x = 6.75
    d = 0.32 * a
    y = 2.0
    c.path([(x - a / 2, y), (x + a / 2, y), (x + a / 2, y + a), (x - a / 2, y + a)], closed=True, width=0.8, fill=tint(FOIL, 0.6))
    c.path([(x - a / 2, y + a), (x - a / 2 + d, y + a + d), (x + a / 2 + d, y + a + d), (x + a / 2, y + a)], closed=True, width=0.8, fill=tint(FOIL, 0.75))
    c.path([(x + a / 2, y), (x + a / 2 + d, y + d), (x + a / 2 + d, y + a + d), (x + a / 2, y + a)], closed=True, width=0.8, fill=tint(FOIL, 0.45))
    c.label((x, 1.35), r"0.16\ \text{cm}^3", pos="center")
    c.text((x, 3.6), "all in one lump", size="footnotesize", color="mutedtext")
    x, h = 11.35, 0.22
    c.path([(x - 1.6, 2.0), (x + 0.8, 2.0), (x + 0.8, 2.0 + h), (x - 1.6, 2.0 + h)], closed=True, width=0.8, fill=tint(FOIL, 0.6))
    c.path([(x - 1.6, 2.0 + h), (x - 0.75, 3.1), (x + 1.65, 3.1), (x + 0.8, 2.0 + h)], closed=True, width=0.8, fill=tint(FOIL, 0.75))
    c.path([(x + 0.8, 2.0), (x + 1.65, 3.1 - h), (x + 1.65, 3.1), (x + 0.8, 2.0 + h)], closed=True, width=0.8, fill=tint(FOIL, 0.45))
    c.label((x, 2.65), r"100\ \text{cm}^2", pos="center")
    c.text((x, 1.35), "0.0016 cm thick", color=TWO)
    for x0, x1, words in ((3.75, 5.75, r"\div\ 2.70\ \text{g/cm}^3"), (7.7, 9.5, r"\div\ 100\ \text{cm}^2")):
        c.arrow((x0, 2.4), (x1, 2.4), color=MARK, width=1.2)
        c.label(((x0 + x1) / 2, 2.85), words, pos="center", color=MARK)
    for x, words in ((1.95, "mass"), (6.75, "volume"), (11.35, "thickness")):
        c.text((x, 0.45), words)
