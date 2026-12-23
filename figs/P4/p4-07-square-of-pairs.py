"""P4, Chapter 7, fig:hit-square. Four of one gas and three of the other: a table with twelve pairs."""

from _p4_07 import INK, ONE, READY, SHAPE, SMALL, WIDE, ball, label, lines, page, tint

from chb.figlib import figure

H = 2.35


@figure("p4-07-square-of-pairs", size=(WIDE, H), kind="drawing",
        alt="A table with four columns, one for each molecule of gas 1, and three rows, one for each molecule of gas 2. Each of the twelve fields shows a "
            "pair of touching balls. Three further columns beside it are empty and dashed for a fourth row.")
def square_of_pairs(c):
    page(c, WIDE, H)
    x0, y0, w, h = 3.3, 0.45, 1.15, 0.95
    top = y0 + 4 * h
    for i in range(4):
        ball(c, x0 + (i + 0.5) * w, top + 0.38, 0.22, ONE, 0.35)
        for j in range(3):
            x, y = x0 + i * w, top - (j + 1) * h
            c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="muted", width=0.6, fill=tint(READY, 0.92))
            ball(c, x + w / 2 - 0.17, y + h / 2, 0.17, ONE, 0.35)
            ball(c, x + w / 2 + 0.17, y + h / 2, 0.17, SHAPE, 0.35)
        c.polygon([(x0 + i * w, y0), (x0 + (i + 1) * w, y0), (x0 + (i + 1) * w, y0 + h), (x0 + i * w, y0 + h)], color="muted", width=0.6, dash="dashed")
    for j in range(3):
        ball(c, x0 - 0.4, top - (j + 0.5) * h, 0.22, SHAPE, 0.35)
    ball(c, x0 - 0.4, y0 + 0.5 * h, 0.22, SHAPE, None, dash="dashed")
    label(c, x0 + 2 * w, top + 1.0, "four of gas 1", ONE, "center")
    lines(c, 0.3, top - 1.1, "three of", "gas 2", color=SHAPE, size=SMALL)
    label(c, x0 + 4 * w + 0.25, top - 1.5 * h + 0.2, r"$4\times3=12$", INK, size="")
    label(c, x0 + 4 * w + 0.25, top - 1.5 * h - 0.3, "pairs", INK)
    label(c, x0 + 4 * w + 0.25, y0 + 0.5 * h + 0.2, "one more row:", "muted")
    label(c, x0 + 4 * w + 0.25, y0 + 0.5 * h - 0.25, "16 pairs", "muted")
