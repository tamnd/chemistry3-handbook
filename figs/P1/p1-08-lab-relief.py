"""P1, Chapter 8, fig:pul-lab-relief. The second row in toothpicks, seen from the side, to scale."""

from _p1_08 import LEFT, PUSH
from _p1_08_relief import FOOT, NAMES, WANT

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
WOOD, CLAY, PLATE = "#D9B26F", "#8C5A3C", "#9AA5B1"
K = 0.092                              # cm of the drawing for one mm
ROW2 = NAMES[2:10]
assert max(WANT.values()) + FOOT <= 60


@figure("p1-08-lab-relief", size=(FULL, 3.2), kind="apparatus",
        alt="A flat plate with a slab of clay, 10 mm thick, seen from the side. Eight toothpicks stand in it, for lithium to "
            "neon. Their sharp ends reach down to the plate, and their cut ends stand 11, 18.5, 16.5, 22.5, 29, 27, 35 and "
            "43 mm above the clay. A ruler stands at the left. At the right one toothpick lies beside a cut mark: height plus "
            "10 mm, measured from the sharp end.")
def relief(c):
    dx, top = 0.95, FOOT * K
    right = 8 * dx + 0.35
    c.polygon([(-0.75, -0.16), (right + 0.45, -0.16), (right + 0.45, 0), (-0.75, 0)], fill=tint(PLATE, 0.4), color="ink", width=0.7)
    c.polygon([(-0.15, 0), (right, 0), (right, top), (-0.15, top)], fill=tint(CLAY, 0.45), color="ink", width=0.7)
    for k, s in enumerate(ROW2):
        x, h = 0.45 + dx * k, top + WANT[s] * K
        c.polygon([(x, 0.02), (x + 0.09, 0.45), (x + 0.09, h), (x - 0.09, h), (x - 0.09, 0.45)], fill=WOOD, color="ink", width=0.6)
        if s in "BO":                   # beside the top, clear of the dashed line
            c.text((x + 0.12, h - 0.16), f"{WANT[s]:g}", pos="right", gap=1, size="footnotesize")
        else:
            c.text((x, h), f"{WANT[s]:g}", pos="above", gap=2, size="footnotesize")
        c.text((x + 0.42, top / 2), s, pos="center", gap=0, color="ink")
    # the steps down
    for a, b in ((1, 2), (4, 5)):
        xa, xb = 0.45 + dx * a, 0.45 + dx * b
        y = top + WANT[ROW2[a]] * K
        c.segment((xa + 0.12, y), (xb + 0.35, y), color=PUSH, width=0.8, dash="dashed")
    # the ruler begins at the top of the clay
    for mm in range(0, 46, 5):
        y = top + mm * K
        c.segment((-1.25, y), (-1.25 + (0.3 if mm % 10 == 0 else 0.18), y), width=0.7)
        if mm % 10 == 0:
            c.text((-1.3, y), str(mm), pos="left", size="footnotesize", gap=2)
    c.segment((-1.25, top), (-1.25, top + 46 * K), width=0.9)
    c.text((-1.35, top + 49.5 * K), "mm above the clay", pos="right", size="footnotesize", gap=0)
    # one toothpick that lies, with the place of the cut
    x0, y0, cut = 9.2, 1.1, (WANT["Li"] + FOOT) * K
    c.polygon([(x0, y0), (x0 + 0.4, y0 + 0.09), (x0 + cut + 1.0, y0 + 0.09), (x0 + cut + 1.0, y0 - 0.09), (x0 + 0.4, y0 - 0.09)],
              fill=WOOD, color="ink", width=0.6)
    c.segment((x0 + cut, y0 - 0.32), (x0 + cut, y0 + 0.32), color=PUSH, width=1.6)
    c.segment((x0, y0 + 0.55), (x0 + cut, y0 + 0.55), color=LEFT, width=0.8)
    for x in (x0, x0 + cut):
        c.segment((x, y0 + 0.45), (x, y0 + 0.65), color=LEFT, width=0.8)
    c.text((x0 + cut / 2, y0 + 0.6), "11 + 10 mm", pos="above", color=LEFT, size="footnotesize", gap=3)
    c.text((x0 + cut + 0.15, y0 - 0.3), "cut here", pos="below", color=PUSH, size="footnotesize", gap=2)
    c.text((x0 + cut / 2 + 0.4, y0 + 1.5), "for lithium", pos="center", size="footnotesize")
