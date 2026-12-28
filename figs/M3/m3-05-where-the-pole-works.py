"""M3, Chapter 5, fig:idx-stress-across. The stress across a round pole that is bent: large outside, nothing in the middle."""

from _propmap import (
    FULL,
    LOAD,
    METAL,
    RIGHT,
    WRONG,
    figure,
    math,
    note,
    page,
    say,
    tint,
)


@figure("m3-05-where-the-pole-works", size=(FULL, 2.7), kind="drawing",
        alt="Left, a piece of a bent pole from the side with arrows across it. At the top they press inward and are long, at the middle they are gone, at the bottom they pull outward and are long. Right, the round section, dark at the top and at the bottom and pale in the middle. "
            "A dashed ring marks the outer tenth of the radius: 19 percent of the mass and 34 percent of the stiffness.")
def across(c):
    page(c, FULL, 2.7)
    y0, r = 3.5, 1.75
    c.polygon([(1.2, y0 - r), (4.6, y0 - r), (4.6, y0 + r), (1.2, y0 + r)], color=METAL, width=1.0, fill=tint(METAL, 0.85))
    c.segment((0.7, y0), (7.4, y0), color="mutedtext", width=0.8, dash="dashed")
    for k in range(-4, 5):
        y, long = y0 + k * r / 4.3, 1.9 * abs(k) / 4
        if k > 0:
            c.path([(4.65 + long, y), (4.65, y)], color=LOAD, width=1.6, arrow="->")
        elif k < 0:
            c.path([(4.65, y), (4.65 + long, y)], color=WRONG, width=1.6, arrow="->")
    say(c, 3.6, 6.15, "pressed, most at the top", color=LOAD)
    say(c, 3.6, 0.95, "pulled, most at the bottom", color=WRONG)
    x1 = 10.4
    n = 24
    for j in range(n):
        lo, hi = -r + 2 * r * j / n, -r + 2 * r * (j + 1) / n
        mid = (lo + hi) / 2
        ink = LOAD if mid > 0 else WRONG
        a, b = [math.sqrt(max(r * r - v * v, 0)) for v in (lo, hi)]
        c.polygon([(x1 - a, y0 + lo), (x1 + a, y0 + lo), (x1 + b, y0 + hi), (x1 - b, y0 + hi)], color=None, width=0, fill=tint(ink, 1 - 0.75 * abs(mid) / r))
    c.circle((x1, y0), r, color="ink", width=1.0, fill=None)
    c.circle((x1, y0), 0.9 * r, color="ink", width=0.8, fill=None, dash="dashed")
    say(c, x1, 6.35, "outside the dashed ring:", "19 percent of the mass", step=0.45)
    say(c, x1, 1.2, "34 percent of the", "stiffness", color=RIGHT)
    note(c, 13.35, 0.3, "model")
