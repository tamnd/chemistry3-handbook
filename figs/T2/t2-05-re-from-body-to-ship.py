"""T2, Chapter 5, fig:cnv-re-from-body-to-ship. Reynolds numbers from a bacterium to a ship."""

from _t2 import GREY, HEAT, MOLECULES, MOMENTUM, STILL, WATER, words
from _t2_05 import math, page, rect, ten, tint

from chb.figlib import FULL, figure

ROWS = ((1e-4, ["bacterium"], "bacterium"), (0.1, ["small swimmer", "of one cell"], "ciliate"), (7500, ["water", "in a tap"], "tap"), (2e5, ["thrown", "baseball"], "ball"),
        (4e6, ["swimming", "person"], "swimmer"), (4e8, ["blue", "whale"], "whale"), (5e9, ["large", "ship"], "ship"))


def picture(c, x, y, what):
    if what == "bacterium":
        c.rounded_rect(x - 0.35, y - 0.14, x + 0.25, y + 0.14, 0.13, color=MOLECULES, width=1.0, fill=tint(MOLECULES, 0.7))
        c.path([(x + 0.25 + 0.05 * k, y + 0.07 * math.sin(1.4 * k)) for k in range(11)], color=MOLECULES, width=0.9)
    elif what == "ciliate":
        pts = [(x + 0.42 * math.cos(t / 20 * math.pi), y + 0.2 * math.sin(t / 20 * math.pi)) for t in range(40)]
        c.polygon(pts, fill=tint(MOLECULES, 0.7), color=MOLECULES, width=1.0)
        for px, py in pts[::3]:
            c.segment((px, py), (x + 1.25 * (px - x), y + 1.5 * (py - y)), color=MOLECULES, width=0.6)
    elif what == "tap":
        c.path([(x - 0.4, y + 0.15), (x, y + 0.15), (x + 0.12, y + 0.1), (x + 0.15, y - 0.05)], color=GREY, width=3.4)
        c.segment((x - 0.15, y + 0.15), (x - 0.15, y + 0.4), color=GREY, width=1.6)
        c.segment((x - 0.32, y + 0.4), (x + 0.02, y + 0.4), color=GREY, width=1.6)
        c.segment((x + 0.15, y - 0.1), (x + 0.15, y - 0.45), color=WATER, width=2.4)
    elif what == "ball":
        c.circle((x, y), 0.24, color="ink", width=0.9, fill="white")
        c.arc((x - 0.33, y), 0.24, -50, 50, color=HEAT, width=0.7)
        c.arc((x + 0.33, y), 0.24, 130, 230, color=HEAT, width=0.7)
        for k in (-0.12, 0.0, 0.12):
            c.segment((x - 0.62, y + k), (x - 0.35, y + k), color=GREY, width=0.6)
    elif what == "swimmer":
        c.path([(x - 0.5 + 0.05 * k, y - 0.1 + 0.03 * math.sin(k)) for k in range(21)], color=WATER, width=0.9)
        c.circle((x + 0.2, y + 0.1), 0.1, color="ink", width=0.6, fill="ink")
        c.path([(x - 0.4, y - 0.02), (x + 0.08, y + 0.04), (x + 0.3, y + 0.34), (x + 0.5, y + 0.12)], color="ink", width=1.6)
    elif what == "whale":
        c.path([(x - 0.55, y), (x - 0.35, y + 0.17), (x, y + 0.2), (x + 0.3, y + 0.06), (x + 0.48, y + 0.02), (x + 0.6, y + 0.18), (x + 0.6, y - 0.12), (x + 0.45, y - 0.04), (x, y - 0.16),
                (x - 0.4, y - 0.14)], closed=True, color=MOMENTUM, width=0.9, fill=tint(MOMENTUM, 0.5))
        c.circle((x - 0.38, y + 0.03), 0.02, color="ink", width=0.4, fill="ink")
    else:
        c.polygon([(x - 0.55, y + 0.02), (x + 0.6, y + 0.02), (x + 0.45, y - 0.2), (x - 0.45, y - 0.2)], fill=tint(MOMENTUM, 0.2), color=MOMENTUM, width=0.8)
        rect(c, x - 0.35, y + 0.02, x + 0.3, y + 0.17, colour=MOMENTUM, fill="white", k=0.0, width=0.8)
        rect(c, x - 0.05, y + 0.17, x + 0.08, y + 0.4, colour=HEAT, fill=HEAT, k=0.3, width=0.8)
        c.path([(x - 0.65 + 0.05 * k, y - 0.2 + 0.025 * math.sin(k)) for k in range(28)], color=WATER, width=0.9)


@figure("t2-05-re-from-body-to-ship", size=(FULL, 2.7), kind="graph",
        alt="An axis in powers of ten from a ten thousandth to ten thousand millions. A bacterium stands at the left end, then a "
            "swimmer of one cell at 0.1, a tap at 7500, a thrown ball, a swimming person, a whale and a ship at the right end. A band near the middle has the "
            "words: only for a pipe.")
def views(c):
    page(c, FULL, 2.7)
    at = lambda v: 0.9 + 11.8 * (math.log10(v) + 5) / 15                                           # noqa: E731
    y = 1.75
    c.arrow((0.5, y), (13.1, y), color="ink", width=0.9)
    for k in range(-4, 11, 2):
        c.segment((at(10.0**k), y - 0.1), (at(10.0**k), y + 0.1), color="ink", width=0.8)
        words(c, at(10.0**k), y - 0.42, ten(k) if k != -2 else "0.01")
    words(c, 6.8, 0.75, "Reynolds number, computed with the length of the body or the width of the pipe")
    rect(c, at(2100), y - 0.1, at(4000), y + 0.1, colour=STILL, fill=STILL, k=0.3, width=0.8)
    places = (1.7, 3.9, 6.3, 7.95, 9.45, 10.95, 12.45)
    for (v, name, what), x in zip(ROWS, places):
        c.circle((at(v), y), 0.075, fill="ink", color="ink", width=0.5)
        c.path([(at(v), y + 0.12), (at(v), y + 0.5), (x, y + 1.0), (x, y + 1.35)], color=GREY, width=0.6, dash="dashed")
        words(c, x, 3.55, name)
        picture(c, x, 4.75, what)
    words(c, 5.9, 5.95, "smooth or wild: the borders 2100 and 4000 are only for a pipe", colour=STILL)
