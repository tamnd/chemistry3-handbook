"""F4, The kit and the safety page, fig:f4-safety-page. The eight rules of the home labs as small pictures."""

import math

from chb.figlib import FULL, figure, tint

COLOURS = "real"
RED, WATER, GLASS, CLAY = "#B3261E", tint("#5B8DB8", 0.7), "#5A6470", "#C98A5B"
WORDS = [("glasses on: points,", "powders, drops"), ("the ball on the table,", "not in the palm"), ("count the points", "at the end"),
         ("no small child,", "no pet"), ("washing soda,", "never caustic soda"), ("no cup", "with a lid"), ("no cleaning", "product, ever"),
         ("the number", "on the wall")]


def no(c, x, y, r=1.02):
    c.circle((x, y), r, color=RED, width=1.8)
    c.segment((x - r * math.cos(0.785), y + r * math.sin(0.785)), (x + r * math.cos(0.785), y - r * math.sin(0.785)), color=RED, width=1.8)


def bottle(c, x, y, h=1.5):
    c.polygon([(x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 0.65 * h), (x + 0.16, y + 0.8 * h), (x + 0.16, y + h), (x - 0.16, y + h),
               (x - 0.16, y + 0.8 * h), (x - 0.42, y + 0.65 * h)], fill="white", color=GLASS, width=1.2)


def pick(c, a, b):
    """A toothpick from a to the point b."""
    c.segment(a, b, color="#9A6B34", width=2.0)


@figure("f4-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. Safety glasses. A ball of clay on a table with a toothpick going into it from above. Five toothpicks in "
            "a row and a paper bag. A small child, crossed out. A packet with the formula Na2CO3 beside a bottle with NaOH that is crossed "
            "out. A cup with a lid, crossed out. A bottle of a cleaning product, crossed out. A sheet with a telephone number.")
def page(c):
    at = [(2.1 + 3.55 * (i % 4), 5.4 - 3.7 * (i // 4)) for i in range(8)]
    for i, ((x, y), (a, b)) in enumerate(zip(at, WORDS, strict=True)):
        c.text((x, y - 0.55), f"{i + 1}  {a}", size="small", gap=0)
        c.text((x, y - 0.98), b, size="small", gap=0)

    x, y = at[0]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y + 0.55, x + s * 0.62 + 0.5, y + 1.3, 0.25, fill=tint("#5B8DB8", 0.85), color=GLASS, width=1.5)
        c.path([(x + s * 1.12, y + 1.05), (x + s * 1.45, y + 1.2)], color=GLASS, width=1.5)
    c.segment((x - 0.12, y + 0.98), (x + 0.12, y + 0.98), color=GLASS, width=1.5)

    x, y = at[1]
    c.segment((x - 1.3, y + 0.15), (x + 1.3, y + 0.15), color=GLASS, width=2.2)
    pick(c, (x, y + 1.95), (x, y + 0.7))
    c.circle((x, y + 0.6), 0.44, fill=CLAY, color="ink", width=0.8)

    x, y = at[2]
    for k in range(5):
        pick(c, (x - 1.25 + 0.24 * k, y + 0.3), (x - 1.25 + 0.24 * k, y + 1.55))
    c.arrow((x - 0.1, y + 0.92), (x + 0.32, y + 0.92), color=GLASS, width=1.1)
    c.polygon([(x + 0.45, y + 0.2), (x + 1.25, y + 0.2), (x + 1.3, y + 1.35), (x + 0.4, y + 1.35)], fill="white", color=GLASS, width=1.2)
    c.path([(x + 0.4, y + 1.35), (x + 0.6, y + 1.6), (x + 1.1, y + 1.6), (x + 1.3, y + 1.35)], color=GLASS, width=1.2)

    x, y = at[3]
    c.circle((x, y + 1.3), 0.3, fill="#F1D3B8", color=GLASS, width=1.2)
    c.polygon([(x - 0.2, y + 0.98), (x + 0.2, y + 0.98), (x + 0.32, y + 0.45), (x - 0.32, y + 0.45)], fill=tint("#5B8DB8", 0.6), color=GLASS, width=1.2)
    for s in (-1, 1):
        c.segment((x + s * 0.13, y + 0.45), (x + s * 0.13, y + 0.2), color=GLASS, width=1.6)
        c.segment((x + s * 0.22, y + 0.9), (x + s * 0.55, y + 1.05), color=GLASS, width=1.4)
    no(c, x, y + 0.88)

    x, y = at[4]
    c.polygon([(x - 1.75, y + 0.2), (x - 0.3, y + 0.2), (x - 0.3, y + 1.6), (x - 1.75, y + 1.6)], fill="white", color=GLASS, width=1.2)
    c.label((x - 1.025, y + 0.9), r"\mathrm{Na_{2}CO_{3}}", pos="center", size="small")
    c.rounded_rect(x + 0.27, y + 0.4, x + 1.53, y + 1.2, 0.08, fill="white", color=GLASS, width=1.2)
    c.rounded_rect(x + 0.4, y + 1.2, x + 1.4, y + 1.42, 0.05, fill=GLASS, color=None)
    c.label((x + 0.9, y + 0.62), r"\mathrm{NaOH}", pos="center", size="small")
    no(c, x + 0.9, y + 0.88)

    x, y = at[5]
    c.polygon([(x - 0.62, y + 0.25), (x + 0.62, y + 0.25), (x + 0.62, y + 0.8), (x - 0.62, y + 0.8)], fill=WATER, color=None)
    c.path([(x - 0.65, y + 1.3), (x - 0.65, y + 0.25), (x + 0.65, y + 0.25), (x + 0.65, y + 1.3)], color=GLASS, width=1.3)
    c.rounded_rect(x - 0.75, y + 1.3, x + 0.75, y + 1.5, 0.05, fill=GLASS, color=None)
    no(c, x, y + 0.88)

    x, y = at[6]
    bottle(c, x, y + 0.15)
    for dy in (0.42, 0.62, 0.82):
        c.segment((x - 0.24, y + dy), (x + 0.24, y + dy), color=GLASS, width=0.8)
    no(c, x, y + 0.9)

    x, y = at[7]
    c.polygon([(x - 0.95, y + 0.1), (x + 0.95, y + 0.1), (x + 0.95, y + 1.8), (x - 0.95, y + 1.8)], fill="white", color=GLASS, width=1.2)
    c.text((x, y + 1.35), "poison", size="small", gap=0)
    c.text((x, y + 0.95), "centre", size="small", gap=0)
    c.segment((x - 0.65, y + 0.45), (x + 0.65, y + 0.45), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.45)
