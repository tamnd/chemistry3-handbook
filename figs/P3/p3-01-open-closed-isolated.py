"""P3, Chapter 1, fig:zer-open-closed-isolated. A cup, a bottle and a vacuum flask, and what crosses the border of each."""

from _p3 import GREY, HEAT, MATTER, STOCK, STRUT, page, tint
from _p3_01 import cup

from chb.figlib import FULL, figure

W, H = FULL, 2.55
TEA, WATER, SOUP = "#B7791F", "#7DB4D8", "#B45309"


def bar(c, p, dx, dy, colour):
    c.segment((p[0] - dx, p[1] - dy), (p[0] + dx, p[1] + dy), color=colour, width=2.0)


@figure("p3-01-open-closed-isolated", size=(W, H), kind="drawing",
        alt="Three vessels with a dashed border. The open cup: an arrow for matter and an arrow for heat both leave it. The closed bottle: the arrow for matter stops at the cap, the arrow for heat "
            "goes through the wall. The vacuum flask with two walls: both arrows stop inside.")
def three_kinds(c):
    page(c, W, H)
    y = 1.65
    # the cup
    x = 2.1
    c.rounded_rect(x - 1.15, y - 0.2, x + 1.5, y + 2.0, 0.15, color=STOCK, width=1.6, dash="dashed")
    cup(c, x, y, 1.7, 1.7, liquid=TEA, level=0.7)
    c.arrow((x - 0.2, y + 1.3), (x - 0.2, y + 2.95), color=MATTER, width=2.0)
    c.arrow((x + 0.5, y + 0.6), (x + 2.15, y + 0.6), color=HEAT, width=2.0)
    c.text((x - 0.2, y + 3.0), STRUT + "vapour", pos="above", color=MATTER, gap=0)
    c.text((x + 1.62, y + 0.68), STRUT + "heat", pos="above right", color=HEAT, gap=0)
    # the bottle
    x = 6.7
    c.rounded_rect(x - 1.05, y - 0.2, x + 1.05, y + 2.85, 0.15, color=STOCK, width=1.6, dash="dashed")
    c.polygon([(x - 0.7, y), (x + 0.7, y), (x + 0.7, y + 1.45), (x - 0.7, y + 1.45)], fill=tint(WATER, 0.5), color=None)
    c.path([(x - 0.25, y + 2.4), (x - 0.25, y + 2.1), (x - 0.7, y + 1.65), (x - 0.7, y), (x + 0.7, y), (x + 0.7, y + 1.65), (x + 0.25, y + 2.1), (x + 0.25, y + 2.4)], color="ink", width=1.3)
    c.polygon([(x - 0.33, y + 2.4), (x + 0.33, y + 2.4), (x + 0.33, y + 2.65), (x - 0.33, y + 2.65)], fill=GREY, color="ink", width=0.9)
    c.arrow((x, y + 1.0), (x, y + 2.25), color=MATTER, width=2.0)
    bar(c, (x, y + 2.31), 0.2, 0, MATTER)
    c.arrow((x + 0.2, y + 0.6), (x + 1.85, y + 0.6), color=HEAT, width=2.0)
    c.text((x + 1.17, y + 0.68), STRUT + "heat", pos="above right", color=HEAT, gap=0)
    # the flask
    x = 11.3
    c.rounded_rect(x - 1.2, y - 0.2, x + 1.2, y + 2.85, 0.15, color=STOCK, width=1.6, dash="dashed")
    c.rounded_rect(x - 0.95, y, x + 0.95, y + 2.35, 0.12, color="ink", width=1.3, fill="white")
    c.rounded_rect(x - 0.7, y + 0.22, x + 0.7, y + 2.3, 0.1, color="ink", width=1.0, fill="white")
    c.polygon([(x - 0.67, y + 0.27), (x + 0.67, y + 0.27), (x + 0.67, y + 1.5), (x - 0.67, y + 1.5)], fill=tint(SOUP, 0.6), color=None)
    c.polygon([(x - 0.7, y + 2.12), (x + 0.7, y + 2.12), (x + 0.7, y + 2.62), (x - 0.7, y + 2.62)], fill=GREY, color="ink", width=0.9)
    c.arrow((x - 0.25, y + 1.05), (x - 0.25, y + 1.98), color=MATTER, width=2.0)
    bar(c, (x - 0.25, y + 2.04), 0.2, 0, MATTER)
    c.arrow((x - 0.35, y + 0.6), (x + 0.58, y + 0.6), color=HEAT, width=2.0)
    bar(c, (x + 0.64, y + 0.6), 0, 0.2, HEAT)
    for x, kind, what in ((2.1, "open", "matter and heat"), (6.7, "closed", "heat"), (11.3, "isolated", "for an hour: nothing")):
        c.text((x, 1.0), STRUT + r"\textbf{" + kind + "}")
        c.text((x, 0.5), STRUT + what, color="mutedtext")
