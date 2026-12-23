"""P4, Chapter 11, fig:hel-who-waits. The turn of the ion as a strip of time, with the numbers of ex:hel-circle."""

from _p4_11 import BACK, FULL, HIDDEN, UNDER, page, tint

from chb.figlib import figure

KA, KB, C = 20, 5.0, 0.10
waits = lambda x, y: (1 / (KA * C * x), 1 / (KB * C * y))
MIXES = (("as in the example", 1, 1), ("twice as much X", 2, 1), ("twice as much Y", 1, 2), ("twice as much of both", 2, 2))
TURNS = [sum(waits(x, y)) for _, x, y in MIXES]
assert [round(TURNS[0] / t, 2) for t in TURNS] == [1.0, 1.11, 1.67, 2.0] and [round(t, 2) for t in TURNS] == [2.5, 2.25, 1.5, 1.25]


@figure("p4-11-who-waits", size=(FULL, 2.4), kind="graph",
        alt="Four strips of time. Each has a short piece, the wait for X, and a long one, the wait for Y. As in the example: 0.5 and 2.0 seconds. "
            "Twice as much X: 0.25 and 2.0. Twice as much Y: 0.5 and 1.0. Twice as much of both: 0.25 and 1.0.")
def strips(c):
    page(c, FULL, 2.4)
    x0, scale = 3.9, 2.75
    c.path([(x0, 0.85), (x0 + 2.72 * scale, 0.85)], arrow="->", width=0.8)
    for t in (0, 0.5, 1, 1.5, 2, 2.5):
        c.segment((x0 + t * scale, 0.85), (x0 + t * scale, 0.73), width=0.8)
        c.text((x0 + t * scale, 0.42), f"{t:g}", pos="center")
    c.text((x0 + 2.72 * scale, 0.85), "time, s", pos="above", gap=4, size="footnotesize")
    c.text((x0 + 0.25 * scale, 5.7), "waits for X", pos="center", color=HIDDEN)
    c.text((x0 + 1.5 * scale, 5.7), "waits for Y", pos="center", color=BACK)
    for i, (words, a, b) in enumerate(MIXES):
        y, (p, q) = 4.55 - 1.05 * i, waits(a, b)
        c.text((x0 - 0.2, y + 0.36), words, pos="left", gap=0)
        for s, e, colour in ((0, p, HIDDEN), (p, p + q, BACK)):
            c.polygon([(x0 + s * scale, y), (x0 + e * scale, y), (x0 + e * scale, y + 0.72), (x0 + s * scale, y + 0.72)], color=colour, width=0.9,
                      fill=tint(colour, 0.72), layer=UNDER)
        c.text((x0 + (p + q) * scale, y + 0.36), f"rate × {TURNS[0] / (p + q):.2f}" if i else "rate × 1", pos="right", gap=5)
