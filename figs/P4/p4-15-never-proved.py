"""P4, Chapter 15, fig:clo-never-proved. A path on a map with white places."""

from _p4_15 import FULL, GREY, NEW, OLD, UNDER, lines, page, tint

from chb.figlib import figure


@figure("p4-15-never-proved",
        size=(FULL, 2.5),
        aspect="auto",
        kind="drawing",
        alt="A map of squares. A path goes from the lower left to the upper right over coloured squares, each with a tick for a "
        "test that the path has passed. Some squares are grey: rivals that a test has ended. The rest are white with a question"
        " mark here and there: lists that nobody has written down.")
def never_proved(c):
    page(c, FULL, 2.5)
    n, m, s = 9, 5, 1.0
    way = [(0, 0), (1, 0), (2, 1), (3, 1), (4, 2), (5, 3), (6, 3), (7, 4)]
    dead = [(2, 3), (5, 1), (6, 1), (3, 3)]
    x0, y0 = 0.3, 0.6
    for i in range(n):
        for j in range(m):
            fill = tint(NEW, 0.7) if (i, j) in way else tint(GREY, 0.6) if (i, j) in dead else "white"
            c.path(
                [(x0 + i * s, y0 + j * s), (x0 + i * s + s, y0 + j * s), (x0 + i * s + s, y0 + j * s + s), (x0 + i * s, y0 + j * s + s)],
                closed=True,
                color="light",
                width=0.6,
                fill=fill,
                layer=UNDER,
            )
    c.path([(x0 + i + 0.5, y0 + j + 0.5) for i, j in way], color=NEW, width=2.0, arrow="->")
    for i, j in dead:
        q = (x0 + i + 0.5, y0 + j + 0.5)
        for a in (1, -1):
            c.segment((q[0] - 0.22, q[1] - 0.22 * a), (q[0] + 0.22, q[1] + 0.22 * a), color=OLD, width=1.4)
    for i, j in ((0, 3), (4, 4), (8, 1), (3, 0), (8, 2), (1, 2)):
        c.text((x0 + i + 0.5, y0 + j + 0.5), "?", pos="center", color="muted")
    for y, fill, a, b in (
        (4.9, tint(NEW, 0.7), "a test that the", "path has passed"),
        (3.3, tint(GREY, 0.6), "a rival that", "a test has ended"),
        (1.7, "white", "a list that nobody", "has written down"),
    ):
        c.path([(9.75, y - 0.45), (10.2, y - 0.45), (10.2, y), (9.75, y)], closed=True, color="muted", width=0.6, fill=fill)
        lines(c, 10.4, y - 0.05, a, b, step=0.5)
