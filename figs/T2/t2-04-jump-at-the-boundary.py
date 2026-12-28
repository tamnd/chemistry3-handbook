"""T2, Chapter 4, fig:mfx-jump-at-the-boundary. Four gases at rest between air and water at 25 °C: the concentration in the water for 1 in the air."""

from _t2 import BACK, GREY, MOLECULES, WATER, page, tint, words
from _t2_04 import ROOM, math, rect

from chb.figlib import FULL, figure


@figure("t2-04-jump-at-the-boundary", size=(FULL, 2.8), kind="graph",
        alt="Four small panels with air on the left at the height 1 and water on the right, on a scale in steps of ten. The water "
            "has 0.016 for nitrogen, 0.032 for oxygen, 0.84 for carbon dioxide and 1,460 for ammonia.")
def views(c):
    page(c, FULL, 2.8)
    low, high = 1.7, 6.0
    h = lambda v: low + (high - low) * (math.log10(v) + 2.5) / 6         # noqa: E731
    for v, name in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")):
        c.segment((1.6, h(v)), (13.1, h(v)), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, 1.45, h(v), name, pos="left")
    for k, (name, s, said) in enumerate((("nitrogen", 0.016, "0.016"), ("oxygen", 0.032, "0.032"), ("carbon dioxide", 0.84, "0.84"), ("ammonia", 1460, "1460"))):
        x = 1.8 + 2.9 * k
        rect(c, x, low, x + 1.25, high, colour=None, fill=ROOM, k=0.9, width=0, layer=BACK)
        rect(c, x + 1.25, low, x + 2.5, high, colour=None, fill=WATER, k=0.75, width=0, layer=BACK)
        c.segment((x, h(1)), (x + 1.25, h(1)), color=MOLECULES, width=2.2)
        c.segment((x + 1.25, h(s)), (x + 2.5, h(s)), color=MOLECULES, width=2.2)
        if abs(h(s) - h(1)) > 0.3:
            c.segment((x + 1.25, h(1)), (x + 1.25, h(s)), color=MOLECULES, width=0.9, dash="dashed")
        words(c, x + 1.25, 6.45, name)
        words(c, x + 1.87, h(s) + (-0.35 if s > 100 else 0.33), said, colour=MOLECULES)
        words(c, x + 0.62, 1.35, "air", colour=ROOM)
        words(c, x + 1.87, 1.35, "water", colour=WATER)
    words(c, 1.8, 0.5, "the concentration in the air is set to 1", pos="right", colour="mutedtext")
