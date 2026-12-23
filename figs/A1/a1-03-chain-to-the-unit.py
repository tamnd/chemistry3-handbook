"""A1, Chapter 3, fig:std-chain. Five comparisons from a tablet to the units, with what was done and the doubt of each link."""

from _a1_03 import BASE, GREY, SALT, STRUT, W, page, tint
from _a1_ideas import box, link

from chb.figlib import FULL, figure


@figure("a1-03-chain-to-the-unit", size=(FULL, 1.75), aspect="auto", kind="map",
        alt="Five boxes from left to right with arrows between them: tablet, sodium hydroxide solution, phthalate, certificate, and current with time and mass. Under the "
            "arrows: titrated, weighed, read, counted electrons. Under the boxes stands the doubt: the solution 0.12 percent, the certificate 0.004 percent.")
def chain(c):
    page(c, FULL, 1.75)
    y, old = 3.05, None
    middles = (1.05, 4.0, 6.95, 9.55, 12.15)
    names = (("a tablet",), ("the base", "in the bottle"), ("the phthalate", "in the jar"), ("its", "certificate"), ("ampere, second,", "kilogram"))
    inks = (GREY, BASE, SALT, SALT, "#0F6868")
    wide = (1.6, 2.2, 2.3, 1.8, 2.5)
    boxes = []
    for k, (x, n, i, w) in enumerate(zip(middles, names, inks, wide, strict=True)):
        boxes.append(box(c, x, y, w, 1.15, n, colour=i, strong=k in (0, 4)))
    for a, b in zip(boxes, boxes[1:], strict=False):
        link(c, a, b, width=1.5)
    for k, (t, u) in enumerate((("titrated", "against it"), ("titrated", "against it"), ("read", "from it"), ("counted", "electrons"))):
        x = (boxes[k][0] + boxes[k][2] / 2 + boxes[k + 1][0] - boxes[k + 1][2] / 2) / 2
        c.text((x, 2.05), STRUT + t, color="mutedtext")
        c.text((x, 1.63), STRUT + u, color="mutedtext")
    c.text((0.05, 0.55), STRUT + "in doubt:", pos="right", color="mutedtext")
    for k, t in ((0, "more"), (1, "0.12 \\%"), (3, "0.004 \\%")):
        x = middles[k] + (0.85 if k == 0 else 0)
        c.text((x + (0.25 if k == 0 else 0), 0.55), STRUT + t)
    c.polygon([(middles[1] - 0.8, 0.95), (middles[4] - 0.6, 0.95), (middles[1] - 0.8, 1.25)], fill=tint(BASE, 0.6), color=None)
    c.text((W / 2, 4.05), STRUT + "each thing was measured against the next one", color="mutedtext")
