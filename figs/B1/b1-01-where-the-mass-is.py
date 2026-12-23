"""B1, Chapter 1, fig:cel-mass. The mass of the model bacterium in femtograms: the whole, and its dry part three times as long."""

from _b1 import DNA, FAMILIES, LIPID, PROTEIN, REST, RNA, STRUT, WATER, page, tint
from _b1_01 import frame
from _b1_numbers import CELL, DRY

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

LEFT, WIDE = 0.33, 12.8                               # the bar of 1000 fg
DRY_FG = 1000 * CELL["mass"] * (1 - CELL["water"])
PARTS = [("protein", "protein", PROTEIN), ("lipid", "lipid", LIPID), ("RNA", "RNA", RNA), ("DNA", "DNA", DNA), ("other", "the rest", REST)]
assert round(DRY_FG) == 300 and abs(sum(DRY.values()) - 1) < 1e-9
assert [round(DRY_FG * DRY[k]) for _, k, _ in PARTS] == [165, 30, 60, 9, 36]


@figure("b1-01-where-the-mass-is", size=(FULL, 2.05), kind="graph",
        alt="Two bars. The upper bar is the whole cell, 1000 femtograms: 700 water and 300 dry mass. Lines lead from the dry part to a lower bar that is three times as long for the same mass: protein 165, lipid 30, RNA 60, DNA 9, other 36.")
def f(c):
    page(c, FULL, 2.05)
    y1, h = 3.45, 0.85
    cut = LEFT + WIDE * CELL["water"]
    right = LEFT + WIDE
    frame(c, LEFT, y1, cut - LEFT, h, fill=tint(WATER, 0.35))
    frame(c, cut, y1, right - cut, h, fill="#FFFFFF")
    c.text(((LEFT + cut) / 2, y1 + h / 2), STRUT + "water 700")
    c.text(((right + cut) / 2, y1 + h / 2), STRUT + "dry mass 300")
    c.text((LEFT, y1 + h), STRUT + "the whole cell: 1000 fg, which is 1 pg", pos="above right", gap=1)
    y0, x = 0.95, right - 3 * WIDE * DRY_FG / 1000
    c.polygon([(cut, y1), (right, y1), (right, y0 + h), (x, y0 + h)], fill="#F1F2F4", color=None, layer=BACK)
    c.segment((cut, y1), (x, y0 + h), color="muted", dash="dashed", width=0.7)
    c.segment((right, y1), (right, y0 + h), color="muted", dash="dashed", width=0.7)
    for words, key, colour in PARTS:
        w = 3 * WIDE * DRY_FG * DRY[key] / 1000
        frame(c, x, y0, w, h, fill=tint(FAMILIES[key], 0.5), color=colour)
        c.text((x + w / 2, y0 + h / 2), STRUT + f"{DRY_FG * DRY[key]:.0f}")
        c.text((x + w / 2, y0), STRUT + words, pos="below", gap=1)
        x += w
