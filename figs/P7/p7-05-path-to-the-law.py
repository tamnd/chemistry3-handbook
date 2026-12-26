"""P7, Chapter 5, fig:nst-path-to-the-law. The two sums before and after the dilution."""

from _p7 import CATION, STRUT, WATER, page, tint
from _p7_05 import G, TEN

from chb.figlib import FULL, figure

DROP = TEN / 1000 * 96.485
assert round(DROP, 1) == 5.7 and G < TEN
LOW, DOWN = 2.0, 0.95


@figure("p7-05-path-to-the-law", size=(FULL, 2.75), kind="energy-profile",
        alt="Two pairs of bars. Before the dilution the metal has a chemical part and a charge part on top, and the water has a chemical part only. Both pairs end at one "
            "height. After it the bar of the water is lower by 5.7 kilojoules for each mole, and the charge part of the metal is lower by the same amount.")
def path(c):
    page(c, FULL, 2.75)
    for x, name, d in ((0.9, "before", 0.0), (7.6, "a tenth of the ions", DOWN)):
        c.text((x + 1.95, 6.6), STRUT + name)
        top = 5.3 - d
        for dx, parts in ((0, ((LOW, tint("#8A9099", 0.45), "chemical part"), (top - 1.0 - LOW, tint(CATION, 0.6), "charge part"))),
                          (2.3, ((top - 1.0, tint(WATER, 0.6), "chemical part"),))):
            y = 1.0
            for h, fill, _ in parts:
                c.path([(x + dx, y), (x + dx + 1.6, y), (x + dx + 1.6, y + h), (x + dx, y + h)], closed=True, width=0.8, fill=fill)
                y += h
        c.segment((x - 0.25, top), (x + 4.15, top), width=1.0, dash="dashed")
        c.segment((x - 0.25, 1.0), (x + 4.15, 1.0), width=0.9)
        c.text((x + 0.8, 2.0), STRUT + "chemical")
        c.text((x + 0.8, (1.0 + LOW + top) / 2), STRUT + "charge")
        c.text((x + 3.1, 2.0), STRUT + "chemical")
        c.text((x + 0.8, 0.6), STRUT + "metal")
        c.text((x + 3.1, 0.6), STRUT + "water")
    c.text((2.85, 5.65), STRUT + "level: at rest")
    c.segment((5.05, 5.3), (13.2, 5.3), width=0.6, dash="dotted", color="muted")
    c.arrow((10.7, 5.26), (10.7, 5.3 - DOWN + 0.03), width=1.3, color="accent")
    c.text((10.85, 5.3 - DOWN / 2), STRUT + "5.7 kJ/mol", pos="right", gap=0, color="accent")
    c.arrow((8.4, 5.26), (8.4, 5.3 - DOWN + 0.03), width=1.3, color="accent")
    c.text((8.55, 5.3 - DOWN / 2), STRUT + "59 mV", pos="right", gap=0, color="accent")
