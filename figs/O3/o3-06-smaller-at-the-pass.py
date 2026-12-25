"""O3, Chapter 6: smaller at the pass."""

from _o3_06 import FILL, GREY, IN, OUT, PASS, RULED_OUT, WATER, ball, dots, lines, math, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-06-smaller-at-the-pass", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two cylinders with a piston on a liquid. Left: two coloured molecules stand apart among grey ones. Right: the two have come nearer and share a dotted half bond, and the piston stands a little lower. A dashed line shows the "
            "old height.")
def smaller_at_the_pass(c):
    page(c, FULL, 2.6)
    for x0, top, name, pair in ((2.2, 4.55, "two free partners", ((3.35, 2.35), (4.75, 3.05))), (8.2, 4.2, "on the pass", ((9.6, 2.5), (10.32, 2.82)))):
        x1 = x0 + 3.6
        c.polygon([(x0, 0.95), (x1, 0.95), (x1, top), (x0, top)], fill=tint(WATER, 0.9), color=None, layer=FILL)
        c.path([(x0, 5.9), (x0, 0.95), (x1, 0.95), (x1, 5.9)], color="ink", width=1.3)
        c.polygon([(x0 + 0.04, top), (x1 - 0.04, top), (x1 - 0.04, top + 0.3), (x0 + 0.04, top + 0.3)], fill=tint(GREY, 0.45), color="ink", width=0.8)
        c.segment((x0 + 1.8, top + 0.3), (x0 + 1.8, 5.95), color="ink", width=3.0)
        c.arrow((x0 + 2.4, 5.95), (x0 + 2.4, top + 0.45), color=RULED_OUT, width=1.3)
        f = (top - 0.95) / 3.6
        for i in range(6):
            for j in range(6):
                u, v = x0 + 0.35 + 0.58 * i, 0.95 + f * (0.3 + 0.6 * j)
                if min(math.hypot(u - a, v - b) for a, b in pair) > 0.56:
                    c.circle((u, v), 0.21, fill=tint(GREY, 0.75), color=GREY, width=0.6)
        for (a, b), colour in zip(pair, (IN, OUT)):
            ball(c, a, b, colour, "", 0.29, 0.4)
        if x0 > 5:
            dots(c, (pair[0][0] + 0.2, pair[0][1] + 0.1), (pair[1][0] - 0.2, pair[1][1] - 0.1), "ink", 4, 0.035)
        words(c, x0 + 1.8, 0.5, name)
    c.segment((5.95, 4.55), (12.6, 4.55), color=PASS, width=1.0, dash="dashed")
    c.arrow((12.35, 4.55), (12.35, 4.2), color=PASS, width=1.0)

    lines(c, 6.95, 5.2, ["the piston", "sinks a little"], PASS)
