"""P4, Chapter 1, fig:rat-where-the-question-stands. The four stations of the chapter and the question on each arrow."""

from _p4_01 import FORWARD, FULL, card, page, tint

from chb.figlib import figure

BOXES = ("signal", "amount", "slope", "rate")
UNITS = ("g, mmHg, mV", "mol", "mol/s", "mol/(L s)")
ASKS = (("What does the", "instrument count?", "Section 1.2"), ("Which points, and", "which moment?", "Sections 1.3, 1.4"),
        ("Which equation, and", "which volume?", "Section 1.1"))


@figure("p4-01-where-the-question-stands", size=(FULL, 1.5), kind="map",
        alt="Four boxes in a row: signal, amount, slope, rate. On the arrow from signal to amount: what does the instrument "
            "count? From amount to slope: which points, and which moment? From slope to rate: which equation, and which volume? "
            "Below all of them: is the instrument quick enough?")
def way(c):
    page(c, FULL, 1.5)
    xs = (1.15, 4.86, 8.57, 12.28)
    for x, name, unit in zip(xs, BOXES, UNITS, strict=True):
        card(c, x - 1.1, 1.1, x + 1.1, 2.25, FORWARD, tint(FORWARD, 0.88), width=1.0)
        c.text((x, 1.88), name, pos="center", color=FORWARD)
        c.text((x, 1.42), unit, pos="center")
    for x, (a, b, where) in zip(xs, ASKS, strict=False):
        c.arrow((x + 1.17, 1.68), (x + 2.54, 1.68), width=1.1)
        for y, words, colour in ((3.55, a, "ink"), (3.13, b, "ink"), (2.62, where, "muted")):
            c.text((x + 1.855, y), words, pos="center", color=colour)
    c.path([(0.05, 0.85), (0.05, 0.68), (13.38, 0.68), (13.38, 0.85)], color="muted", width=0.6)
    c.text((6.72, 0.32), "Is the instrument quick enough for all of this? Section 1.5", pos="center")
