"""A3, Chapter 8, fig:ppr-half. Eight molecules in five cups, after no, one, two and three steps."""

from _a3_08 import FIRST, GREY, WATER, field, page, tint, words

from chb.figlib import FULL, figure

H = 3.2
ROWS = ((8,), (4, 4), (2, 4, 2), (1, 3, 3, 1))


@figure("a3-08-half-goes-on", size=(FULL, H), kind="particles",
        alt="Four rows of five cups, numbered 0 to 4. At the start eight balls are in cup 0. After one step four and four are in cups 0 and 1. After two steps the "
            "numbers are 2, 4 and 2. After three steps they are 1, 3, 3 and 1. Arrows show that half of each cup goes on.")
def half(c):
    page(c, FULL, H)
    x = lambda k: 4.15 + 2.0 * k
    for k in range(5):
        words(c, x(k), 7.75, f"cup {k}", "mutedtext")
    for r, row in enumerate(ROWS):
        y = 6.15 - 1.85 * r
        words(c, 0.2, y + 0.55, ("at the start", "after 1 step", "after 2 steps", "after 3 steps")[r], pos="right")
        for k in range(5):
            c.path([(x(k) - 0.72, y + 1.15), (x(k) - 0.62, y), (x(k) + 0.62, y), (x(k) + 0.72, y + 1.15)], color="ink", width=1.1)
            field(c, x(k) - 0.61, y + 0.02, x(k) + 0.61, y + 0.25, tint(WATER, 0.8))
            n = row[k] if k < len(row) else 0
            for j in range(n):
                per = min(4, n)
                u = x(k) + 0.29 * (j % 4 - (min(per, n - 4 * (j // 4)) - 1) / 2)
                c.circle((u, y + 0.17 + 0.3 * (j // 4)), 0.125, fill=FIRST, color=FIRST, width=0.5)
            if n:
                words(c, x(k), y + 0.87, str(n) if r < 3 else rf"{n} of 8", FIRST)
                if r < 3:
                    c.arrow((x(k) + 0.1, y - 0.08), (x(k + 1) - 0.35, y - 0.62), color=WATER, width=1.0)
                    c.arrow((x(k) - 0.1, y - 0.08), (x(k) - 0.1, y - 0.62), color=GREY, width=1.0)
