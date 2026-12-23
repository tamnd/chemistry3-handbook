"""S15, Chapter 12, fig:sig-reading-a-jug. A jug with marks 50 mL apart and an eye at the height of the water."""

from _s15 import MARK, STRUT, WATER, page

from chb.figlib import FULL, figure, tint

STEP = 0.0165                                      # cm for each mL
LEVEL = 110


@figure("s15-12-reading-a-jug", size=(FULL, 1.9), kind="drawing",
        alt=("A jug with marks at 50, 100, 150 and 200 mL. The water stands a little over the mark for 100. A dashed line goes from the "
             "water to an eye at the same height, and the words say about 110 mL."))
def draw(c):
    page(c, FULL, 1.9)
    y0, h = 0.35, 240 * STEP
    a, b = 1.35, 1.6                                   # half of the width at the foot and at the edge
    t = a + (b - a) * LEVEL * STEP / h
    c.path([(4.0 - a, y0), (4.0 + a, y0), (4.0 + t, y0 + LEVEL * STEP), (4.0 - t, y0 + LEVEL * STEP)], closed=True, color=None, fill=tint(WATER, 0.72))
    c.segment((4.0 - t, y0 + LEVEL * STEP), (4.0 + t, y0 + LEVEL * STEP), color=WATER, width=1.0)
    c.path([(4.0 - b - 0.25, y0 + h + 0.1), (4.0 - b, y0 + h - 0.15), (4.0 - a, y0), (4.0 + a, y0), (4.0 + b, y0 + h)], width=1.3)
    for v in (50, 100, 150, 200):
        y = y0 + v * STEP
        c.segment((3.6, y), (4.4, y), width=1.1)
        c.text((4.5, y), STRUT + str(v), pos="right")
    c.text((3.0, y0 + 200 * STEP), STRUT + "mL")
    y = y0 + LEVEL * STEP
    c.segment((4.0 + t + 0.1, y), (9.2, y), color=MARK, width=0.9, dash="dashed")
    c.text((7.5, y + 0.35), STRUT + "about 110 mL")
    c.path([(9.3, y), (9.75, y + 0.33), (10.3, y + 0.42), (11.0, y)], width=1.2, smooth=True)
    c.path([(9.3, y), (9.75, y - 0.33), (10.3, y - 0.42), (11.0, y)], width=1.2, smooth=True)
    c.circle((9.85, y), 0.27, width=0.9, fill=tint(MARK, 0.5))
    c.circle((9.74, y), 0.11, width=0.4, fill="ink")
    c.text((10.1, y - 0.95), STRUT + "the eye at the height")
    c.text((10.1, y - 1.4), STRUT + "of the water")
