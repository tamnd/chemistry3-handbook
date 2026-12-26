"""T1, Chapter 10, Section 6. The levels of our model against the stream, and four empty circles for the reader."""

from _t1_10 import FULL, GREY, WATER, dot, figure, page, plot, words

H = 3.2
MODEL = ((2.2, 4.8), (3.0, 7.5), (3.8, 11.1), (4.4, 14.3))
assert round(14.3 / 4.8, 1) == 3.0


@figure("t1-10-lab-levels", size=(FULL, H), kind="graph",
        alt="A graph with the stream in millilitres a second from 0 to 5 and the level in centimetres from 0 to 20. Four full points are marked as calculated: 2.2 and 4.8, 3.0 and 7.5, 3.8 and 11.1, 4.4 and 14.3. Beside the graph stand four empty circles with the words: yours, to draw.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.1, 9.4, 6.9), (0, 5.1), (0, 20.5), range(6), (0, 5, 10, 15, 20), "Stream, mL/s", "Level above the holes, cm", grid=True)
    for u, v in MODEL:
        dot(c, at(u, v), WATER, 0.12)
    words(c, at(2.6, 0)[0], at(0, 12.4)[1], "calculated", colour=WATER)
    c.segment((at(3.0, 0)[0], at(0, 12)[1]), at(3.72, 11.2), color="muted", width=0.6)
    words(c, 11.5, at(0, 14)[1], "yours, to draw", colour=GREY)
    for k in range(4):
        c.circle((10.7 + 0.53 * k, at(0, 11.5)[1]), 0.13, color=GREY, width=1.2, fill="white")
