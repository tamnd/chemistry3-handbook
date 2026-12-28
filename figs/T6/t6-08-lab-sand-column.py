"""T6, Chapter 8, Section 7. The things of the lab: a filter holder with sand on a cup, the ladder of colours, the measure, the pulse, a free cup."""

from _t6 import BACK, GREY, page, says, scatter, tint, words
from _t6_07 import cup
from _t6_08 import FULL, SAND, figure

COLOURS = "real"
H = 2.8


@figure("t6-08-lab-sand-column", size=(FULL, H), kind="apparatus",
        alt="A tray with all the things of the lab. On the left a filter holder with a flat bed of damp sand stands on a clear cup, and a little pale water is in the cup. Beside it a cup with a strip of tape, the measure, a cup with dark colour, the pulse, a free cup, a jug with water and a spoon. On the right four cups on white paper, marked 1, 1/2, 1/4 and 1/8, from dark to pale.")
def way(c):
    page(c, FULL, H)
    # the tray
    c.path([(0.15, 0.95), (0.35, 0.72), (13.05, 0.72), (13.25, 0.95)], color=GREY, width=2.0)
    base = 0.85
    # the bed on its cup
    x = 2.2
    cup(c, x, base, w=1.9, h=2.4, level=0.22, colour=0.12)
    top = base + 2.4
    c.path([(x - 1.35, top + 0.06), (x + 1.35, top + 0.06)], color=GREY, width=3.0)
    c.path([(x - 1.45, top + 2.5), (x - 0.5, top + 0.12), (x + 0.5, top + 0.12), (x + 1.45, top + 2.5)], closed=True, color=GREY, width=1.8, fill="#ffffff")
    c.path([(x - 1.3, top + 2.62), (x - 0.42, top + 0.2), (x + 0.42, top + 0.2), (x + 1.3, top + 2.62)], color="#B8A98A", width=1.2)
    c.path([(x - 0.98, top + 1.72), (x - 0.42, top + 0.22), (x + 0.42, top + 0.22), (x + 0.98, top + 1.72)], closed=True, color=SAND, width=1.0, fill=tint(SAND, 0.45))
    for u, v in scatter(75, x - 0.95, top + 0.3, x + 0.95, top + 1.65, r=0.05, seed=5):
        if abs(u - x) < 0.38 + (v - top - 0.2) * 0.37:
            c.circle((u, v), 0.035, fill=SAND, color=SAND, width=0.3)
    c.circle((x, base + 1.7), 0.06, fill=tint("#7048E8", 0.7), color=None, width=0)
    c.circle((x, base + 1.15), 0.06, fill=tint("#7048E8", 0.7), color=None, width=0)
    words(c, 4.35, 5.55, "damp sand", pos="right")
    c.segment((4.25, 5.55), (x + 0.75, top + 1.35), color=GREY, width=0.9)
    words(c, 4.35, 6.15, "coffee filter", pos="right")
    c.segment((4.25, 6.15), (x + 1.25, top + 2.5), color=GREY, width=0.9)
    words(c, 4.35, 4.95, "filter holder", pos="right")
    c.segment((4.25, 4.95), (x + 0.86, top + 0.92), color=GREY, width=0.9)
    # measure, pulse, free
    for x, name, colour, level in ((4.65, "measure", None, 0.4), (6.05, "pulse", 1.0, 0.4), (7.45, "free", None, 0.0)):
        cup(c, x, base, w=1.15, h=1.5, level=level, colour=colour)
        words(c, x, base + 1.85, name)
    c.path([(4.65 - 0.54, base + 0.6), (4.65 + 0.54, base + 0.6)], color="#D9A400", width=3.2)
    # the ladder on white paper
    c.path([(8.35, 0.8), (12.95, 0.8), (12.95, 3.1), (8.35, 3.1)], closed=True, color="light", width=1.2, fill="#ffffff", layer=BACK)
    for k, (name, colour) in enumerate((("$1$", 1.0), ("$1/2$", 0.5), ("$1/4$", 0.25), ("$1/8$", 0.125))):
        cup(c, 8.95 + 1.13 * k, base, w=1.0, h=1.35, level=0.42, colour=colour)
        words(c, 8.95 + 1.13 * k, base + 1.7, name)
    words(c, 10.65, 3.45, "white paper: four strengths to compare", colour="mutedtext")
    # jug and spoon
    jx, jy = 8.6, 4.35
    c.path([(jx - 0.7, jy), (jx + 0.7, jy), (jx + 0.76, jy + 0.85), (jx - 0.76, jy + 0.85)], closed=True, color=None, width=0, fill=tint("#74C0FC", 0.7))
    c.path([(jx - 0.95, jy + 1.75), (jx - 0.8, jy + 1.5), (jx - 0.7, jy), (jx + 0.7, jy), (jx + 0.8, jy + 1.6)], color=GREY, width=1.8)
    c.path([(jx + 0.78, jy + 1.35), (jx + 1.25, jy + 1.3), (jx + 1.2, jy + 0.45), (jx + 0.74, jy + 0.35)], color=GREY, width=2.2)
    for k in range(1, 5):
        c.segment((jx - 0.55, jy + 0.3 * k), (jx - 0.25, jy + 0.3 * k), color=GREY, width=0.8)
    words(c, jx, 6.4, "jug, clear water")
    c.circle((11.0, 4.75), 0.32, color=GREY, width=1.6, fill=tint(GREY, 0.8))
    c.segment((11.28, 4.9), (12.8, 5.7), color=GREY, width=3.0)
    words(c, 12.0, 6.4, "spoon")
    says(c, 13.3, 0.3, "drawn, not to scale; the tray holds what drips")
