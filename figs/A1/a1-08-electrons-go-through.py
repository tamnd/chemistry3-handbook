"""A1, Chapter 8, fig:rdx-electrons-go. Four electrons go from four thiosulfate ions through iodine and manganese to one molecule of oxygen."""

from _a1_08 import ANALYTE, GLASS, STRUT, TITRANT, W, ce, lines, page, row, tint

from chb.figlib import FULL, figure

H = 2.65
TAKES = {"O2": 4, "Mn": 2 * 2, "I2": 2 * 2, "S2O3": 4 * 1}
assert set(TAKES.values()) == {4}
STANDS = ((1.05, ANALYTE, ("oxygen", ce("O2"))), (4.85, GLASS, ("manganese", "2 atoms")), (8.65, GLASS, ("iodine", ce("I2", 2))), (12.35, TITRANT, ("thiosulfate", ce("S2O3^2-", 4))))


@figure("a1-08-electrons-go-through", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rooms in a row. In the first room oxygen takes four electrons from manganese, in the second manganese takes four from iodide, and in the "
            "third iodine takes four from thiosulfate. Manganese and iodine stand in the doors between the rooms.")
def rooms(c):
    page(c, FULL, H)
    edges = (0.1, 4.85, 8.65, W - 0.1)
    for k, name in enumerate(("first room", "second room", "third room")):
        a, b = edges[k], edges[k + 1]
        c.path([(a, 1.45), (b, 1.45), (b, 5.75), (a, 5.75)], closed=True, color="muted", width=1.0, fill=tint(GLASS, 0.96), layer=0)
        c.text(((a + b) / 2, 6.2), STRUT + name)
    for x, colour, words in STANDS:
        wide = 1.75 if x < 2 or x > 11 else 2.0
        c.rounded_rect(x - wide / 2, 2.95, x + wide / 2, 4.35, 0.14, fill="white", color=colour, width=1.4)
        lines(c, x, 3.65, words, color=colour)
    for (x, _, _), (xx, _, _) in zip(STANDS, STANDS[1:], strict=False):
        a, b = xx - (1.05 if xx < 10 else 0.95), x + (1.05 if x > 2 else 0.95)
        m = (a + b) / 2
        c.arrow((a, 3.4), (b, 3.4), width=1.1)
        row(c, m, 3.8, 4, step=0.31)
        c.text((m, 2.55), STRUT + "4 electrons", color="mutedtext")
    for x, words in ((2.95, ("oxygen takes,", "manganese gives")), (6.75, ("manganese takes,", "iodide gives")), (10.5, ("iodine takes,", "thiosulfate gives"))):
        lines(c, x, 0.7, words, color="mutedtext")
    for x in (4.85, 8.65):
        c.rounded_rect(x - 0.8, 4.48, x + 0.8, 4.95, 0.05, fill=tint(GLASS, 0.96), color=None)
        c.text((x, 4.7), STRUT + "in and out", color="mutedtext")
