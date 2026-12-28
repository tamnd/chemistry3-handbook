"""A3, Chapter 5, fig:glw-noise-two-ways. The error of one reading for a colour and for a glow, computed for a model."""

from _a3_05 import FULL, GLOW, GREY, YIELD, absorbance, graph, log, log10, page, sqrt, whole, words

from chb.figlib import figure


@figure("a3-05-noise-of-two-ways", size=(FULL, 3.2), kind="graph",
        alt="A graph with both axes in powers of ten, the concentration of quinine from 0.001 to 50 milligrams in a litre and "
            "the error of one reading from 0.01 percent to 10,000 percent. The grey line for the colour falls from 1,300 "
            "percent to 0.04 percent. The blue line for the glow lies far lower on the left, at 2 percent, and falls to 0.05 "
            "percent. The two meet near 25 milligrams.")
def fig(c):
    page(c, FULL, 3.2)
    lamps, quiver, catch, blank = 1e11, 0.0005, 0.01, whole(absorbance(0.01))


    def colour(x):
        a = absorbance(10 ** x)
        return log10(100 * sqrt(1 / (lamps * 10 ** -a) + quiver ** 2) / log(10) / a)


    def glow(x):
        k = lamps * YIELD * catch
        s, b = k * whole(absorbance(10 ** x)), k * blank
        return log10(100 * sqrt(s + b + (quiver * (s + b)) ** 2) / s)


    f = graph(c, (1.9, 1.35, 12.9, 6.9), (-3, 1.7), (-2, 4), (-3, -2, -1, 0, 1), (-2, -1, 0, 1, 2, 3, 4), "quinine / (mg/L)", "error of one reading / \\%",
              xticklabels=("0.001", "0.01", "0.1", "1", "10"), yticklabels=("0.01", "0.1", "1", "10", "100", "1{,}000", "10{,}000"))
    f.curve(colour, color=GREY, width=2.0)
    f.curve(glow, color=GLOW, width=2.0)
    words(c, *f(-1.6, 2.35), "as a colour", pos="right", color="mutedtext")
    words(c, *f(-2.75, -0.85), "as a glow", pos="right", color=GLOW)
    words(c, 12.9, 6.6, "a model", pos="left", color="mutedtext")
    assert 100 < 10 ** (colour(-3) - glow(-3)) < 2000 and abs(colour(1.4) - glow(1.4)) < 0.05
