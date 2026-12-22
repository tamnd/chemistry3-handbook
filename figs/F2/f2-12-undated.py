"""F2, Chapter 12, fig:nbk-undated. What the report of 2011 found in the notebooks, and what each line can do."""

from _f2_12 import ASK, OK, said, title

from chb.figlib import FULL, figure, tint

ROWS = [("no dates", "a date", "puts the batches in order"), ("the amount not always there", "a mass with its unit", "can be laid beside the limit"),
        ("leaders did not always read", "a second name below", "makes somebody ask")]
HIGH = 0.85 + 0.72 * len(ROWS)


@figure("f2-12-undated", size=(FULL, HIGH / 2.54), kind="graph",
        alt="A table with three rows. " + " ".join(f"In the notebooks: {a}. What could stand there: {b}. It {d}." for a, b, d in ROWS))
def undated(c):
    c.view(0, 13.46, 0, HIGH)
    top = HIGH - 0.72
    for x0, x1, colour in ((0.05, 4.7, ASK), (5.4, 8.9, OK), (9.0, 13.4, OK)):
        c.polygon([(x0, 0.08), (x1, 0.08), (x1, top), (x0, top)], fill=tint(colour, 0.9), color=None)
    title(c, 0.25, HIGH - 0.35, "found in the notebooks", color=ASK, pos="right")
    title(c, 5.6, HIGH - 0.35, "a line on the page", color=OK, pos="right")
    title(c, 9.2, HIGH - 0.35, "what it does", color=OK, pos="right")
    for i, (a, b, d) in enumerate(ROWS):
        y = top - 0.36 - 0.72 * i
        said(c, 0.25, y, a)
        c.arrow((4.8, y), (5.3, y), width=0.9)
        said(c, 5.6, y, b)
        said(c, 9.2, y, d)
        if i:
            c.segment((0.05, y + 0.36), (13.4, y + 0.36), color="light", width=0.6)
