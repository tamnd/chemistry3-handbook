"""F2, Chapter 9, fig:tlc-plate-and-chamber. A plate of silica in its closed chamber."""

from _f2_09 import note
from _f2_09_plate import LIQUID, WATER, page, plate, tint, vessel

from chb.figlib import WIDE, figure


@figure("f2-09-plate-and-chamber", size=(WIDE, 2.75), kind="apparatus",
        alt="A plate leans in a wide glass with a lid. A paper stands against the wall. The liquid at the bottom reaches the end of the plate and stays below the start line. The front has climbed half way.")
def plate_and_chamber(c):
    page(c, WIDE, 2.75)
    x, y, k = 4.2, 0.35, 0.068
    vessel(c, x, y, 3.9, 5.7, 0.42)
    p = plate(c, (x - 15 * k + 0.1, y + 0.06), k, front=None, lamp=False, lanes=(7, 15, 23), names=("", "", ""))
    c.path([p(0.3, -11.8), p(29.7, -11.8), p(29.7, 31), p(0.3, 31)], closed=True, fill=tint(LIQUID, 0.8), color=None)
    c.segment(p(0.3, 31), p(29.7, 31), color=WATER, width=1.0, dash="dashed")
    c.segment(p(1.8, 0), p(28.2, 0), color="#6B6B6B", width=0.9)
    for u in (7, 15, 23):
        c.segment(p(u, -1.4), p(u, 1.4), color="#6B6B6B", width=0.9)
    c.path([(x - 1.95, y + 0.42), (x + 1.95, y + 0.42)], color=LIQUID, width=0.8)
    for at, q, words in (((6.75, 6.35), (x + 1.7, y + 5.78), "lid"), ((6.75, 5.0), p(27, 48), "dry layer of silica"), ((6.75, 3.75), p(28.5, 31), "front of the liquid"),
                         ((6.75, 2.1), p(28.2, 0), "start line, in pencil"), ((6.75, 0.62), (x + 1.7, y + 0.25), "liquid, under the line")):
        note(c, at, q, words)
    c.segment((1.75, 4.9), (x - 1.8, 4.4), color="muted", width=0.6)
    for i, w in enumerate(("wet paper", "on the wall")):
        c.text((1.7, 5.05 - 0.38 * i), w, pos="left", gap=0, size="footnotesize")
