import math

from _p8 import EDGE, GRAIN, STRUT, WATER, page, tint

from chb.figlib import BACK, WIDE, figure


@figure("p8-01-problem-tent", size=(WIDE, 2.4), kind="drawing",
        alt="Two threads of cloth, cut through, with a hole of the width 2r between them. Water lies on top with the depth h, and it "
            "hangs through the hole as a half ball.")
def tent(c):
    page(c, WIDE, 2.4)
    x, y, r, h = 5.0, 2.3, 1.1, 2.6
    half = [(x + r * math.cos(t), y + r * math.sin(t)) for t in [math.pi + math.pi * n / 40 for n in range(41)]]
    c.path([(0.6, y + 0.45), (x - r - 0.35, y + 0.45), (x - r, y), *half, (x + r, y), (x + r + 0.35, y + 0.45), (9.4, y + 0.45),
            (9.4, y + h), (0.6, y + h)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
    c.segment((0.6, y + h), (9.4, y + h), color=EDGE, width=1.4)
    c.path(half, color=EDGE, width=1.8)
    for a, b in ((0.6, x - r), (x + r, 9.4)):
        c.rounded_rect(a, y - 0.45, b, y + 0.45, 0.44, color="ink", width=1.0, fill=tint(GRAIN, 0.45))
        c.text(((a + b) / 2, y), STRUT + "thread")
    c.arrow((x, y), (x + r, y), width=0.8)
    c.text((x + r / 2, y + 0.05), "$r$", pos="above", gap=1)
    c.arrow((9.75, y), (9.75, y + h), width=0.8, both=True)
    c.text((9.85, y + h / 2), "$h$", pos="right", gap=2)
    c.text((2.4, y + 1.6), STRUT + "rain")
    c.text((9.2, 0.7), STRUT + "inside the tent", pos="left")
