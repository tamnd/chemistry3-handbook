"""O3, Chapter 9, fig:cuh-answer-three-shapes. Shares and products of the three shapes."""

from _o3_09 import A_INK, B_INK, C_INK, model, page, say, shares, tint

from chb.figlib import FULL, figure

SHARE, MADE = shares((0, 4, 8)), shares((72, 68, 70))
assert [round(100 * x, 1) for x in SHARE] == [80.7, 16.1, 3.2] and [round(100 * x, 1) for x in MADE] == [12.1, 60.8, 27.1]


@figure("o3-09-answer-three-shapes", size=(FULL, 2.4), kind="graph",
        alt="Two rows of bars. Shares: shape 1 has 80.7 percent, shape 2 has 16.1 and shape 3 has 3.2. Products: product 1 has 12.1 "
            "percent, product 2 has 60.8 and product 3 has 27.1.")
def views(c):
    page(c, FULL, 2.4)
    for x0, title, part in ((0.9, "shares, from the valleys", SHARE), (7.5, "products, from the passes", MADE)):
        say(c, x0, 5.6, title, pos="right")
        for k, (p, ink) in enumerate(zip(part, (A_INK, B_INK, C_INK), strict=True)):
            y = 4.6 - 1.2 * k
            say(c, x0 - 0.45, y, str(k + 1), color=ink)
            u = 4.2 * p
            c.path([(x0, y - 0.32), (x0 + u, y - 0.32), (x0 + u, y + 0.32), (x0, y + 0.32)], closed=True, color=ink, width=0.9, fill=tint(ink, 0.45))
            say(c, x0 + u + 0.15, y, f"{100 * p:.1f} \\%", pos="right", color=ink)
    say(c, 0.45, 0.9, "valleys 0, 4, 8 kJ/mol", pos="right", color="mutedtext")
    say(c, 7.05, 0.9, "passes 72, 68, 70 kJ/mol", pos="right", color="mutedtext")
    model(c, 13.3, 0.3)
