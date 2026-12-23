"""S14, Chapter 8, fig:met-summary-pool. The pool in the middle, what follows from it, and what it leaves open."""

import math

from _s14_08 import FILL, MARK, METALLIC, POOL, STRUT, around, core, electron, page, spread, tint

from chb.figlib import FULL, figure

BOXES = ((0.15, 4.75, ("bends", "each core finds the same", "neighbours again")), (8.95, 4.75, ("conducts", "the electrons drift,", "the cores stay")),
         (0.15, 2.45, ("harder as an alloy", "another size disturbs", "the rows")), (8.95, 2.45, ("passes heat on", "electrons carry energy", "over many rows")))


@figure("s14-08-summary-pool", size=(FULL, 2.85), kind="map",
        alt="In the middle seven cores in a pool with seven electrons. Arrows go to four boxes: it bends, it conducts, it is harder as an alloy, it passes heat on. Under them a dashed box "
            "with three open questions: colour, silicon, mercury.")
def summary_pool(c):
    page(c, FULL, 2.85)
    x, y, d = 6.73, 4.55, 0.78
    cores, big = around(x, y, d), d + 0.42
    c.circle((x, y), big, fill=POOL, color=METALLIC, width=1.2, layer=FILL)
    for p in spread(7, (x - big, y - big, x + big, y + big), cores, 0.2, 0.08, seed=2, gap=0.2, inside=lambda p: math.dist(p, (x, y)) < big - 0.12):
        electron(c, *p, 0.08)
    for p in cores:
        core(c, p, r=0.2)
    c.text((x, y + big + 0.35), STRUT + "cores in a pool")
    for x0, y0, (head, a, b) in BOXES:
        x1 = x0 + 4.35
        c.rounded_rect(x0, y0, x1, y0 + 1.85, 0.18, fill=tint(METALLIC, 0.9), color=METALLIC, width=0.9)
        c.text(((x0 + x1) / 2, y0 + 1.48), STRUT + head, color=METALLIC)
        c.text(((x0 + x1) / 2, y0 + 0.92), STRUT + a, size="small")
        c.text(((x0 + x1) / 2, y0 + 0.42), STRUT + b, size="small")
        side = 1 if x0 > x else -1
        ym = y0 + 0.92
        dy = 0.55 if ym > y else -0.55
        c.arrow((x + side * math.sqrt(big ** 2 - dy ** 2) + 0.08 * side, y + dy), ((x0 if side > 0 else x1) - 0.08 * side, y + dy * 1.6), color=METALLIC, width=1.8)
    c.rounded_rect(0.15, 0.3, 13.3, 1.75, 0.18, color=MARK, width=1.0, dash="dashed")
    c.text((x, 1.36), STRUT + "not in this picture", color=MARK)
    c.text((x, 0.75), STRUT + "why copper is red, why warm silicon conducts better, why mercury is a liquid", size="small")
