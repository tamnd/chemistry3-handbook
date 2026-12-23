"""E1, Chapter 6, fig:pan-scratch. A scratch in stainless steel gets its skin back."""

from _e1 import page
from _e1_06 import CHROME, OXYGEN, STEEL, oxygen, quad, tint

from chb.figlib import FILL, FULL, MARK, figure

WORDS = (("a closed skin", ""), ("a fork cuts", "through it"), ("oxygen comes to", "the bare steel"), ("the skin is", "closed again"))


@figure("e1-06-scratch-mends", size=(FULL, 1.85), kind="drawing",
        alt="Four cuts through the same piece of steel, side by side. First a purple skin covers it. Then the tip of a fork cuts a groove "
            "through the skin into the metal. Then molecules of oxygen come to the bare groove. Last the skin also covers the groove.")
def mends(c):
    page(c, FULL, 1.85)
    for k, (one, two) in enumerate(WORDS):
        x, w, y, m = 0.1 + 3.36 * k, 3.0, 2.1, 0.0
        m = x + w / 2
        groove = [(m - 0.42, y), (m - 0.05, y - 0.72), (m + 0.05, y - 0.72), (m + 0.42, y)]
        top = [(x, y), *(groove if k else []), (x + w, y)]
        c.path([(x, 0.95), *top, (x + w, 0.95)], closed=True, color=None, fill=tint(STEEL, 0.6), layer=FILL)
        if k in (0, 3):
            c.path(top, color=CHROME, width=4.0, layer=MARK)
        else:
            c.path([(x, y), (m - 0.42, y)], color=CHROME, width=4.0, layer=MARK)
            c.path([(m + 0.42, y), (x + w, y)], color=CHROME, width=4.0, layer=MARK)
        if k == 1:
            c.path([(m - 0.03, y - 0.68), (m - 0.3, y + 0.35), (m - 0.14, y + 1.9), (m + 0.2, y + 1.9), (m + 0.28, y + 0.35), (m + 0.05, y - 0.68)], closed=True, color=STEEL, width=0.9,
                   fill="#C9CED4", layer=FILL)
            c.text((m + 0.35, y + 1.2), "fork", pos="right")
        if k == 2:
            for p, q, t in (((m - 0.75, y + 1.35), (m - 0.12, y - 0.2), 10), ((m + 0.75, y + 1.15), (m + 0.14, y - 0.2), 70), ((m + 0.05, y + 1.75), (m, y - 0.4), 130)):
                oxygen(c, p, t)
                c.arrow((p[0] + 0.25 * (q[0] - p[0]), p[1] + 0.25 * (q[1] - p[1])), q, color=OXYGEN, width=1.0)
        if k == 0:
            c.text((m, 1.45), "steel", pos="center")
        c.text((m, 0.62), one, pos="center")
        c.text((m, 0.2), two, pos="center")
