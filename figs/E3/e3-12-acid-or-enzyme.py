"""E3, Chapter 12, fig:mbc-acid-or-enzyme. Two roads from milk to cheese: the charge goes, or the coat goes."""

from _e3_12 import (
    ACID,
    FULL,
    PROTEIN,
    arrow,
    atom,
    casein,
    drop,
    figure,
    math,
    page,
    panel,
    rod,
    scissors,
    words,
)


@figure("e3-12-acid-or-enzyme", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Two rows that begin with a casein ball in a long coat. In the upper row bacteria bring acid, the coat falls flat "
            "without a charge, and the curd is soft, at pH 4.6. In the lower row an enzyme cuts the coat off at pH 6.6, calcium "
            "stays inside, and the curd is firm.")
def acid_or_enzyme(c):
    page(c, FULL, 3.1)
    for y0, color in ((4.15, ACID), (0.3, PROTEIN)):
        panel(c, 0.15, y0, 13.31, y0 + 3.4, color, 0.95)
    for y in (5.95, 2.1):
        casein(c, 1.5, y, 0.6, "long")
        words(c, 1.5, y - 1.4, "ball in fresh milk", color="mutedtext")
        arrow(c, (2.85, y), (5.0, y))
        arrow(c, (7.7, y), (9.6, y))
    for k in range(3):
        rod(c, 3.45 + 0.45 * k, 6.45 + 0.12 * (k % 2), 0.4, 0.15, 60 - 50 * k)
    words(c, 3.92, 5.5, "acid", color=ACID)
    scissors(c, 3.9, 2.55, 0.26, 180)
    words(c, 3.92, 1.65, "enzyme", color=PROTEIN)
    casein(c, 6.35, 5.95, 0.6, "flat")
    words(c, 6.35, 4.55, "no charge, pH 4.6")
    casein(c, 6.35, 2.1, 0.6, "none")
    for a in (20, 95, 170, 245, 320):
        c.path([(6.35 + 0.8 * math.cos(math.radians(a)), 2.1 + 0.8 * math.sin(math.radians(a))), (6.35 + 1.0 * math.cos(math.radians(a + 6)), 2.1 + 1.0 * math.sin(math.radians(a + 6)))], color=PROTEIN, width=1.2)
    atom(c, 6.35, 2.1, r"Ca^{2+}")
    words(c, 6.35, 0.7, "no coat, pH 6.6")
    for y in (5.95, 2.1):
        soft = y > 4
        step, size = (0.62, 0.24) if soft else (0.46, 0.25)
        for i in range(5):
            for j in range(3):
                if soft and (i + 2 * j) % 4 == 3:
                    drop(c, 10.3 + step * i, y - 0.55 + step * j, 0.1)
                else:
                    casein(c, 10.3 + step * i + (0 if soft else 0.3), y - (0.55 if soft else 0.42) + step * j, size, "none")
    words(c, 11.55, 4.55, "a soft curd")
    words(c, 11.55, 0.7, "a firm curd")
