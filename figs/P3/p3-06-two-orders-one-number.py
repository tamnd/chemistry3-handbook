"""P3, Chapter 6, fig:gib-two-orders-one-number. Four corners of a tile on a hill: two orders, one sum."""

from _p3_06 import BIG, COLD, GREY, HEAT, STOCK, page, say, tint

from chb.figlib import FULL, figure

H = 3.0
A, B, C, D = 10, 13, 14, 19                                          # heights: south-west, south-east, north-west, north-east
assert (D - C) - (B - A) == (D - B) - (C - A) == D - C - B + A == 2


@figure("p3-06-two-orders-one-number", size=(FULL, H), kind="drawing",
        alt="Left: a tile on a hill, seen from the side, with four poles. Their heights are 10 and 13 in front and 14 and 19 behind. The front edge climbs by 3 and the back edge by 5. The left edge climbs by 4 and the "
            "right edge by 6. Right: 5 minus 3 is 2, and 6 minus 4 is 2.")
def tile(c):
    page(c, FULL, H)
    k = 0.2
    foot = {"A": (0.9, 1.0), "B": (4.6, 0.55), "C": (3.0, 2.3), "D": (6.7, 1.85)}
    high = {"A": A, "B": B, "C": C, "D": D}
    top = {n: (x, y + k * high[n]) for n, (x, y) in foot.items()}
    c.polygon([foot[n] for n in "ABDC"], fill=tint(GREY, 0.9), color=GREY, width=0.5)
    c.polygon([top[n] for n in "ABDC"], fill=tint("#15803D", 0.8), color=STOCK, width=0.6)
    for n in "ABCD":
        c.segment(foot[n], top[n], color=GREY, width=0.8, dash="dashed" if n == "C" else "solid")
        c.circle(top[n], 0.08, color=None, fill="ink")
        say(c, *top[n], str(high[n]), pos="above" if n in "CD" else "left" if n == "A" else "right", gap=4)
    for p, q, col, words, pos in (("A", "B", HEAT, "$+3$", "below"), ("C", "D", HEAT, "$+5$", "above"), ("A", "C", COLD, "$+4$", "above left"), ("B", "D", COLD, "$+6$", "below right")):
        (x0, y0), (x1, y1) = top[p], top[q]
        c.arrow((x0 + 0.08 * (x1 - x0), y0 + 0.08 * (y1 - y0)), (x0 + 0.94 * (x1 - x0), y0 + 0.94 * (y1 - y0)), color=col, width=1.5)
        u = 0.35 if p == "A" and q == "B" else 0.5
        say(c, x0 + u * (x1 - x0), y0 + u * (y1 - y0), words, col, pos, gap=4)
    say(c, *((foot["A"][0] + foot["B"][0]) / 2, 0.45), "east", HEAT)
    say(c, 6.15, 0.95, "north", COLD, "right")
    x = 8.4
    say(c, x, 6.4, "climb to the east,", HEAT, "right", gap=0)
    say(c, x, 5.95, "behind minus in front", HEAT, "right", gap=0)
    say(c, x, 5.2, "$(19 - 14) - (13 - 10) = 2$", HEAT, "right", gap=0)
    say(c, x, 4.0, "climb to the north,", COLD, "right", gap=0)
    say(c, x, 3.55, "right minus left", COLD, "right", gap=0)
    say(c, x, 2.8, "$(19 - 13) - (14 - 10) = 2$", COLD, "right", gap=0)
    say(c, x, 1.55, "both are", "ink", "right", gap=0)
    say(c, x, 0.95, "$19 - 14 - 13 + 10$", "ink", "right", gap=0)
    assert x + 5 < BIG
