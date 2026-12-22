"""P1, Chapter 7, fig:per-ball-in-a-well. A spring shoots a ball out of a well: what the spring gave is the price of the way up plus the rest."""

from _p1_07 import ACC, WARM, tint

from chb.figlib import FULL, figure

DEPTH, LEFT = (3.0, 1.5), (1.0, 2.5)                        # two wells and the same spring: price and rest, in one unit
GAVE = [d + k for d, k in zip(DEPTH, LEFT, strict=True)]
assert GAVE[0] == GAVE[1] == 4.0


@figure("p1-07-ball-in-a-well", size=(FULL, 2.8), kind="drawing",
        alt="Two wells in section, one deep and one shallow, each with a ball on the same spring at the bottom. The ball leaves the deep well "
            "with a short arrow, and the shallow one with a long arrow. Beside each well stands a bar of the same height, for the energy of the "
            "spring. In the deep well most of the bar is the price of the way up. In the shallow well most of it is left at the edge.")
def ball_in_a_well(c):
    c.fixed = 1.0
    for x, d, k in ((0.0, DEPTH[0], LEFT[0]), (6.6, DEPTH[1], LEFT[1])):
        w = 0.55
        c.polygon([(x - 1.35, 0), (x - w, 0), (x - w, -d - 0.62), (x + w, -d - 0.62), (x + w, 0), (x + 1.35, 0), (x + 1.35, -4.1), (x - 1.35, -4.1)],
                  fill=tint("#8A6D3B", 0.7), color="none", width=0)
        c.path([(x - 1.35, 0), (x - w, 0), (x - w, -d - 0.62), (x + w, -d - 0.62), (x + w, 0), (x + 1.35, 0)], width=1.3)
        n = 8
        c.path([(x + (0.2 if j % 2 else -0.2), -d - 0.6 + 0.4 * j / n) for j in range(n + 1)], width=1.1, color=WARM)
        c.circle((x, -d), 0.19, n=40, fill=tint(ACC, 0.3), color="ink", width=0.9)
        c.segment((x, -d + 0.3), (x, 0.15), width=0.8, dash="dashed", color="muted")
        c.circle((x, 0.35), 0.19, n=40, fill=tint(ACC, 0.3), color="ink", width=0.9)
        c.arrow((x, 0.6), (x, 0.6 + 0.42 * k), width=1.8, color=ACC)
        b = x + 1.75                                        # the bar: one unit is one unit of the depth
        c.polygon([(b, -d), (b + 0.5, -d), (b + 0.5, 0), (b, 0)], fill=tint(WARM, 0.6), width=0.9)
        c.polygon([(b, 0), (b + 0.5, 0), (b + 0.5, k), (b, k)], fill=tint(ACC, 0.6), width=0.9)
        c.text((b + 0.65, -d / 2), "price of the way up", pos="right", gap=0)
        c.text((b + 0.65, k / 2), "left at the edge", pos="right", gap=0, color=ACC)
    c.view(-1.4, 11.7, -4.15, 2.65)
