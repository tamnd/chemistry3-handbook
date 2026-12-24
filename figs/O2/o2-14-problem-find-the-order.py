"""O2, Chapter 14, fig:ser-problem-order. What is known of a chain of six units."""

from _o2_14 import IN, NOTE, OUT, lines, page, panel, unit, words

from chb.figlib import FULL, figure

H = 2.3


@figure("o2-14-problem-find-the-order", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four fields. Pieces: S G, G F, F V and G A, each as two linked circles. The count: two of G, one each of S, A, F and V. The mark: a yellow flag on a circle S at the left end of a "
            "chain of open circles. The knife: a chain with a circle F, cut behind it, and two pieces of five units and one unit.")
def witnesses(c):
    page(c, FULL, H)
    for x0, y0, x1, y1, name in ((0.08, 2.95, 6.65, 5.76, "pieces of two units"), (6.8, 2.95, 13.38, 5.76, "the count"), (0.08, 0.08, 6.65, 2.8, "the mark"),
                                 (6.8, 0.08, 13.38, 2.8, "the knife behind F")):
        panel(c, x0, y0, x1, y1, "muted", 0.985)
        words(c, x0 + 0.25, y1 - 0.38, name, pos="right")
    r = 0.27

    def row(x, y, letters, colours=None):
        for k, t in enumerate(letters):
            if k:
                c.path([(x + 0.75 * k - 0.75 + r, y), (x + 0.75 * k - r, y)], color="ink", width=1.1)
            unit(c, x + 0.75 * k, y, t, (colours or {}).get(k, "muted"), r)

    for (x, y), t in zip(((1.35, 4.65), (4.4, 4.65), (1.35, 3.6), (4.4, 3.6)), ("GF", "SG", "FV", "GA"), strict=True):
        row(x, y, t)
    for k, t in enumerate("GGSAFV"):
        unit(c, 7.6 + 0.95 * k, 4.1, t, "muted", r)
    row(1.55, 1.25, ["S", "", "", "", "", ""], {0: NOTE})
    c.path([(1.55, 1.25 + r), (1.55, 2.0)], color=NOTE, width=1.2)
    c.polygon([(1.55, 2.0), (1.55, 1.7), (1.0, 1.85)], fill="#FACC15", color=NOTE, width=0.8)
    words(c, 0.75, 1.25, "N", IN)
    row(7.3, 1.45, ["", "", "", "", "F"], {4: OUT})
    unit(c, 11.4, 1.45, "", "muted", r)
    c.path([(10.85, 0.95), (10.85, 1.95)], color=OUT, width=1.5, dash="dashed")
    lines(c, 8.8, 0.62, ["five units"], "ink")
    lines(c, 11.7, 0.62, ["one unit"], "ink")
