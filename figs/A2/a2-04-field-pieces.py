"""A2, Chapter 4, fig:frg-field. The fourteen questions with "what left" lit, and what the question means."""

from _a2_04 import FULL, GREY, ION, LOST, PAPER, figure, page, plus, strip, tint, words


@figure("a2-04-field-pieces", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Above, the fourteen questions of the volume in two rows, with the fourth, what left, lit. Below, a chain of six rings "
            "breaks. Four rings with a plus charge go to a sheet with one bar and are caught. Two rings in dashed red go away, and "
            "beside them stands the question: what left?")
def field(c):
    page(c, FULL, 3.2)
    strip(c, 0, 13.46, 8.08, 4)
    for k in range(6):
        c.circle((0.55 + 0.52 * k, 3.0), 0.24, color=GREY, width=1.2, fill="white")
    words(c, 1.85, 2.3, "one ion")
    plus(c, 1.85, 3.6, 0.17)
    c.arrow((3.65, 3.2), (4.6, 4.1), color=GREY, width=1.2)
    c.arrow((3.65, 2.8), (4.6, 1.75), color=LOST, width=1.2, dash="densely dashed")
    for k in range(4):
        c.circle((5.1 + 0.52 * k, 4.3), 0.24, color=ION, width=1.4, fill=tint(ION, 0.85))
    plus(c, 5.88, 4.85, 0.17, ION)
    c.arrow((7.2, 4.3), (8.3, 4.3), color=GREY, width=1.2)
    c.rounded_rect(8.6, 3.2, 11.1, 5.4, 0.1, color=GREY, width=0.8, fill=PAPER)
    c.segment((8.85, 3.5), (10.85, 3.5), color="ink", width=0.7)
    c.segment((10.0, 3.5), (10.0, 5.1), color=ION, width=2.4)
    words(c, 12.25, 4.3, "caught")
    for k in range(2):
        c.circle((5.1 + 0.52 * k, 1.45), 0.24, color=LOST, width=1.6, dash="densely dashed", fill=tint(LOST, 0.9))
    c.arrow((6.1, 1.45), (8.3, 1.45), color=LOST, width=1.2, dash="densely dashed")
    c.rounded_rect(8.6, 0.85, 13.3, 2.05, 0.1, color=LOST, width=1.4, dash="densely dashed", fill="white")
    words(c, 10.95, 1.45, "What left?", colour=LOST, size="large")
