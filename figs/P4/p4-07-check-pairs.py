"""P4, Chapter 7, fig:hit-check-pairs. A box and three tables of pairs for the check question."""

from _p4_07 import FULL, INK, ONE, READY, SHAPE, WARM, ball, crowd, label, page, tint

from chb.figlib import figure

H = 2.35


@figure("p4-07-check-pairs", size=(FULL, H), kind="drawing",
        alt="On the left a box that had six molecules of gas 1 and four of gas 2, with two of gas 2 crossed out. On the right three tables of pairs: A has "
            "six columns and four rows, B has three columns and four rows, C has six columns and two rows.")
def check_pairs(c):
    page(c, FULL, H)
    x0, y0, s = 0.45, 0.75, 4.0
    c.rounded_rect(x0, y0, x0 + s, y0 + s, 0.06, color=INK, width=1.0)
    spots = crowd(10, (x0 + 0.1, y0 + 0.1, x0 + s - 0.1, y0 + s - 0.1), 0.24, 9, 0.25)
    for i, (u, v) in enumerate(spots):
        gone = i in (6, 7)
        ball(c, u, v, 0.24, ONE if i < 6 else SHAPE, None if gone else 0.35, dash="dashed" if gone else "solid")
        if gone:
            for t in (-1, 1):
                c.segment((u - 0.2, v - 0.2 * t), (u + 0.2, v + 0.2 * t), color=WARM, width=1.0)
    label(c, x0 + s / 2, 0.35, "two of gas 2 are gone", WARM, "center")
    label(c, x0, 5.2, "gas 1", ONE)
    label(c, x0 + s, 5.2, "gas 2", SHAPE, "left")
    w = 0.36
    for name, cols, rows, x in (("A", 6, 4, 5.75), ("B", 3, 4, 8.7), ("C", 6, 2, 10.75)):
        y1 = 4.0
        for i in range(cols):
            ball(c, x + (i + 0.5) * w, y1 + 0.24, 0.12, ONE, 0.35, 0.6)
            for j in range(rows):
                u, v = x + i * w, y1 - (j + 1) * w
                c.polygon([(u, v), (u + w, v), (u + w, v + w), (u, v + w)], color="muted", width=0.6, fill=tint(READY, 0.88))
        for j in range(rows):
            ball(c, x - 0.22, y1 - (j + 0.5) * w, 0.12, SHAPE, 0.35, 0.6)
        label(c, x + cols * w / 2, 1.9, name, INK, "center", size="")
