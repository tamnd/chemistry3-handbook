"""P4, Chapter 13, fig:jum-error-must-be-faster. What starts the reaction, and what tells the time."""

from _p4_13 import BACK, FORWARD, FULL, HIDDEN, card, lines, math, page, way

from chb.figlib import figure

ROWS = (("stream", "mixing", "a place on the tube"), ("jump", "a push", "an electronic clock"), ("two lamps", "the first flash", "the delay of the second"), ("mirror", "the first flash", "a way of light"))


@figure("p4-13-error-must-be-faster", size=(FULL, 2.55), kind="drawing",
        alt="Left, crossed out: a stopwatch beside a runner's track, with the words my hand must be faster. Right, a small table: stream, jump, two lamps and mirror, each with what starts the reaction and what tells the time.")
def error(c):
    page(c, FULL, 2.55)
    card(c, 0.05, 0.4, 3.9, 6.0)
    c.circle((1.97, 3.5), 0.95, n=80, width=1.3)
    c.segment((1.97, 4.45), (1.97, 4.75), width=3)
    c.segment((1.97, 3.5), (1.97 + 0.6 * math.cos(1.0), 3.5 + 0.6 * math.sin(1.0)), width=1.6)
    lines(c, 1.97, 1.75, "my hand must be", "faster than that")
    for p, q in (((0.55, 5.1), (3.4, 2.25)), ((0.55, 2.25), (3.4, 5.1))):
        c.segment(p, q, color=BACK, width=1.6)
    xs = (4.3, 6.4, 9.2)
    c.text((xs[1], 5.6), "what starts it", pos="right", gap=0, color=HIDDEN)
    c.text((xs[2], 5.6), "what tells the time", pos="right", gap=0, color=FORWARD)
    for i, row in enumerate(ROWS):
        y = 4.7 - 1.15 * i
        c.segment((4.3, y + 0.5), (13.3, y + 0.5), color="light", width=0.7)
        for x, words, colour in zip(xs, row, ("ink", HIDDEN, FORWARD), strict=True):
            c.text((x, y - 0.05), words, pos="right", gap=0, color=colour)
