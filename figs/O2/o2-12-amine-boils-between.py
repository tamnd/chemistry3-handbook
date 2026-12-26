"""O2, Chapter 12, fig:amn-boils-between. The boiling points of two alkanes, amines and alcohols of nearly one mass, and of trimethylamine."""

from _o2_12 import IN, PAIR, TRAFFIC, page, words

from chb.figlib import FULL, figure

H = 2.3
ROWS = ((4.0, ((0, "butane"), (49, "propan-1-amine"), (97, "propan-1-ol"))),
        (2.4, ((36, "pentane"), (78, "butan-1-amine"), (117, "butan-1-ol"))))
INK = (TRAFFIC, PAIR, IN)


@figure("o2-12-amine-boils-between", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two rows of dots over one axis of temperature in °C. First row: butane at 0, propan-1-amine at 49 and propan-1-ol at 97. Second row: pentane at 36, butan-1-amine at 78 and butan-1-ol at "
            "117. An open dot above the rows is trimethylamine at 2, straight above butane.")
def boils(c):
    page(c, FULL, H)

    def at(t):
        return 1.35 + 0.0905 * t

    c.path([(0.5, 1.2), (13.2, 1.2)], color="ink", width=1.0, arrow="->")
    for t in range(0, 121, 20):
        c.path([(at(t), 1.2), (at(t), 1.08)], color="ink", width=1.0)
        words(c, at(t), 0.8, f"{t}")
    words(c, 13.3, 0.32, "boiling point in °C", pos="left")
    for y, row in ROWS:
        c.path([(at(row[0][0]), y), (at(row[-1][0]), y)], color="muted", width=0.8)
        for (t, name), ink in zip(row, INK, strict=True):
            c.path([(at(t), 1.2), (at(t), y)], color="muted", width=0.6, dash="dotted")
            c.circle((at(t), y), 0.13, n=40, color=None, fill=ink)
            words(c, at(t) + (0.78 if t == 0 else 0), y + 0.45, name, ink)
            words(c, at(t) + 0.2, y - 0.3, f"{t}", ink, pos="right")
    c.path([(at(2), 1.2), (at(2), 5.3)], color="muted", width=0.6, dash="dotted")
    c.circle((at(2), 5.3), 0.15, n=40, color=PAIR, width=1.3, fill="white")
    words(c, at(2) + 0.35, 5.3, "2, trimethylamine: no H at the nitrogen atom", PAIR, pos="right")
