from _p8 import GLASS, GREY, REPEL, STRUT, body, both, page, tint
from _p8_drop import necking

from chb.figlib import FULL, MARK, figure

COLOURS = "real"


@figure("p8-01-half-stays-behind", size=(FULL, 3.1), kind="drawing",
        alt="A large drop hangs from a tube by a thin neck. A dashed line goes through the neck. The part above it is marked as water "
            "that stays at the tube, the part below as water that falls on the scale. The outer radius r of the tube is marked.")
def stays_behind(c):
    page(c, FULL, 3.1)
    x, top, k, r = 5.0, 6.3, 1.95, 0.737
    neck = necking(r)
    body(c, both(neck, x, top - k * 3.0, k), width=1.5)
    c.path([(x - k * r, top), (x + k * r, top), (x + k * r, 7.6), (x - k * r, 7.6)], closed=True, color=None, fill=tint(GLASS, 0.75))
    for q in (-k * r, k * r):
        c.segment((x + q, top), (x + q, 7.6), color=GREY, width=2.0)
    cut = top - k * 0.8
    c.segment((x - 1.9, cut), (x + 2.3, cut), color=REPEL, width=1.5, dash="dashed", layer=MARK)
    c.text((x + 2.35, cut), STRUT + "here it breaks", pos="right", color=REPEL, gap=2)
    c.arrow((x, 6.75), (x + k * r, 6.75), color="ink", width=0.8)
    c.text((x + k * r / 2, 6.8), "$r$", pos="above", gap=1)
    c.segment((x + 0.7, 5.75), (x + 2.35, 6.0), color="muted", width=0.5, layer=MARK)
    c.text((x + 2.35, 6.0), STRUT + "stays at the tube", pos="right", gap=2)
    c.segment((x + 0.9, 2.3), (x + 2.35, 2.3), color="muted", width=0.5, layer=MARK)
    c.text((x + 2.35, 2.5), STRUT + "falls on the scale,", pos="right", gap=2)
    c.text((x + 2.35, 2.05), STRUT + "about 0.6 of $2\\pi r\\gamma/g$", pos="right", gap=2)
