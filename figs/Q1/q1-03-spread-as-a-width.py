"""Q1, Chapter 3, fig:ope-spread-as-a-width. Two bells with the average 5 and the spreads 0.8 and 2."""

from _q1_03 import INK, MINUS, PLUS, W90, frame, math, page, text, under

from chb.figlib import figure

H = 2.2


def bell(s):
    return lambda x: math.exp(-((x - 5) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


@figure("q1-03-spread-as-a-width", size=(W90, H), kind="graph",
        alt="One graph with two hills around the same middle. The narrow hill is high, and its bar reaches a short way to each side. The wide hill is low, and its bar reaches two and a half times as far.")
def spreads(c):
    page(c, W90, H)
    f = frame(c, (0, 10), (0, 0.55), (1.0, 1.55, 10.4, 5.0))
    f.axes("x", "", "", "", xticks=(5,), xticklabels=[r"\langle x\rangle"], yticks=(), over=0.3)
    for s, col, dash, y, name in ((0.8, PLUS, "solid", 1.0, "narrow"), (2.0, MINUS, "dashed", 0.45, "wide")):
        under(c, f, bell(s), 0, 10, col, 0.88)
        f.curve(bell(s), 0, 10, color=col, width=1.8, dash=dash)
        a, b = f(5 - s, 0)[0], f(5 + s, 0)[0]
        ybar = f(5 - s, bell(s)(5 - s))[1]
        c.arrow((a, ybar), (b, ybar), color=col, width=1.3, both=True)
        text(c, b + 0.15, ybar + 0.12, rf"{name}: $\Delta x$ to each side", col, "right", gap=2)
    text(c, 5.7, 0.4, "one average, two spreads", INK)
