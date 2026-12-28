"""T3, Chapter 4, fig:svt-share-of-the-heap. The waste of medicine firms by mass, from a survey."""

from _t3 import GONE, GREY, ROUND, STRUT, WATER, page, says, words
from _t3_04 import bar

from chb.figlib import figure


@figure("t3-04-share-of-the-heap", size=(5.3, 2.3), kind="graph", aspect="auto",
     alt="Four bars of the waste of medicine firms in percent of its mass: solvent 58, water 28, raw materials 8, other things 6. A bracket joins solvent and water, together 86 percent.")
def share(c):
    page(c, 5.3, 2.3)
    x0, cm = 3.2, 0.125
    for k, (name, v, ink) in enumerate((("solvent", 58, ROUND), ("water", 28, WATER), ("raw materials", 8, GONE), ("other things", 6, GREY))):
        y = 4.55 - 0.95 * k
        bar(c, x0, y, v * cm, 0.6, ink, hatch=k == 2)
        c.text((x0 - 0.15, y + 0.3), STRUT + name, pos="left", gap=0)
        c.text((x0 + v * cm + 0.15, y + 0.3), STRUT + f"{v}\\%", pos="right", gap=0)
    c.path([(11.6, 5.1), (11.8, 5.1), (11.8, 3.65), (11.6, 3.65)], color=GREY, width=0.8)
    words(c, 12.6, 4.38, ["86\\%", "liquids"])
    says(c, 13.2, 0.4, "claimed by a survey of firms")
