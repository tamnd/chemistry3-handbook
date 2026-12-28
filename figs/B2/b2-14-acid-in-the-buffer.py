"""B2, Chapter 14, acid in the buffer."""

from _b2_14 import curve, dot, graph, math, page, words

from chb.figlib import FULL, figure

H = 2.8


@figure("b2-14-acid-in-the-buffer", size=(FULL, H), kind="graph",
        alt="Two curves of the pH against the acid that comes in, from 0 to 22 mmol/L. Both start at 7.40. With the lungs the curve falls slowly to 7.0 at 14 and then steeply. In the closed bottle it falls at once below 7 and ends near 5.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 23), (5, 7.5), (1.1, 1.35, 13.0, 6.3), range(0, 25, 4)[:6], (5, 5.5, 6, 6.5, 7, 7.5), "acid that comes in, mmol/L", "pH", yl=("5", "5.5", "6", "6.5", "7", "7.5"), down=0.9)
    lungs = lambda a: 6.1 + math.log10((24 - a) / 1.2)
    closed = lambda a: 6.1 + math.log10((24 - a) / (1.2 + a))
    assert (round(lungs(0), 2), round(lungs(5), 2), round(closed(5), 2)) == (7.40, 7.30, 6.59)
    for g, ink in ((lungs, "#0E7490"), (closed, "#BE123C")):
        curve(c, f, g, 0, 22, ink, width=2.2)
        dot(c, f(5, g(5)), ink, 0.12)
    words(c, f(5.2, 0)[0], f(0, 7.42)[1], "7.30", "#0E7490", pos="right")
    words(c, f(5.2, 0)[0], f(0, 6.73)[1], "6.59", "#BE123C", pos="right")
    words(c, f(11.5, 0)[0], f(0, 7.3)[1], "the lungs take the new CO₂ away", "#0E7490", pos="right")
    words(c, f(8.5, 0)[0], f(0, 6.0)[1], "closed bottle", "#BE123C", pos="left")
