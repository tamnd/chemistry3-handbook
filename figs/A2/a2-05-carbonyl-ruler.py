"""A2, Chapter 5, fig:ifr-carbonyl-ruler. Typical places of the C=O band. Above the line are the ketones and the aldehyde, below it the C=O with O, N or a halogen beside it."""

from _a2_05 import FULL, INFRARED, WIDTH, page, text

from chb.figlib import figure

H = 3.3
ABOVE = ((1685, "ketone on a ring", 1), (1715, "ketone", 1), (1725, "aldehyde", 2), (1750, "ketone, ring of 5", 1), (1775, "ketone, ring of 4", 2))
BELOW = ((1650, "amide", 1), (1710, "acid", 1), (1735, "ester", 1), (1775, "ester of a phenol", 2), (1800, "acyl halide", 1))


@figure("a2-05-carbonyl-ruler", size=(FULL, H), kind="graph",
        alt="A line from 1820 at the left to 1650 at the right with marks. Above it: ring of four 1775, ring of five 1750, aldehyde 1725, ketone 1715, ketone on a benzene ring 1685. Below it: anhydride 1820 and 1760, acyl halide 1800, ester of a phenol 1770 to 1780, ester 1735, acid 1710, amide 1650.")
def ruler(c):
    page(c, FULL, H)
    x = lambda v: 0.4 + (1832 - v) / 196 * (WIDTH - 0.8)
    line, step = 4.45, 1.25
    c.segment((x(1832), line), (x(1636), line), width=1.0)
    for v in range(1640, 1831, 10):
        c.tick((x(v), line), (0, 1), length=4)
    for rows, way in ((ABOVE, 1), (BELOW, -1)):
        for v, words, level in rows:
            y = line + way * (0.45 + step * (level - 1) + (0.35 if way > 0 else 0))
            c.segment((x(v), line), (x(v), y), color=INFRARED, width=1.0)
            c.circle((x(v), line), 0.07, n=24, color=INFRARED, fill=INFRARED)
            dx = {"ester of a phenol": -0.4}.get(words, 0)
            a, b = (y + 0.7, y + 0.25) if way > 0 else (y - 0.25, y - 0.7)
            text(c, x(v) + dx, a, words)
            text(c, x(v) + dx, b, "1770 to 1780" if "phenol" in words else str(v), color=INFRARED)
    c.segment((x(1780), line), (x(1770), line), color=INFRARED, width=4)
    low = line - 0.45 - 2 * step - 0.1
    for v in (1820, 1760):
        c.segment((x(v), line), (x(v), low), color=INFRARED, width=1.0, dash="dashed")
        c.circle((x(v), line), 0.07, n=24, color=INFRARED, fill=INFRARED)
    c.segment((x(1820), low), (x(1760), low), color=INFRARED, width=1.0, dash="dashed")
    text(c, (x(1820) + x(1760)) / 2, low - 0.28, "anhydride, two bands")
    text(c, (x(1820) + x(1760)) / 2, low - 0.75, "1820 and 1760", color=INFRARED)
    text(c, WIDTH - 0.3, 1.25, "wavenumbers in cm$^{-1}$", pos="left", gap=0, size="small")
