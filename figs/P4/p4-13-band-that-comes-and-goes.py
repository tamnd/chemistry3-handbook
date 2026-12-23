"""P4, Chapter 13, fig:jum-band-that-comes-and-goes. Two colours of the row against time."""

from _p4_13 import BETWEEN, END, FORMED, FULL, HIDDEN, LIFE, frame, math, page, spectrum

from chb.figlib import figure

TOP = [spectrum(BETWEEN, 0), spectrum(END, 1e3)]
assert abs(spectrum(BETWEEN, LIFE) / TOP[0] - math.exp(-1)) < 0.02 and abs(spectrum(END, LIFE) / TOP[1] - (1 - math.exp(-1))) < 0.02


@figure("p4-13-band-that-comes-and-goes", size=(FULL, 2.6), kind="graph",
        alt="Two curves over 10 microseconds. The hidden band falls from 100 to 37 percent at 2 microseconds and on to zero. The band of the product rises from zero to 63 percent at 2 microseconds and on to 100.")
def two(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 10), (0, 100), (1.2, 1.05, 11.9, 5.6))
    f.axes("t", "\\mathrm{height,\\ part\\ of\\ the\\ largest}", "µs", "\\%", xticks=range(0, 11, 2), yticks=(0, 25, 50, 75, 100), over=0.3)
    f.curve(lambda t: 100 * math.exp(-t / LIFE), 0, 10, color=HIDDEN, width=2.2)
    f.curve(lambda t: 100 * (1 - math.exp(-t / LIFE)), 0, 10, color=FORMED, width=2.2)
    c.path([tuple(f(2, 0)), tuple(f(2, 100))], color="muted", width=1.0, dash="dashed")
    for v, colour in ((36.8, HIDDEN), (63.2, FORMED)):
        c.point(f(2, v), color=colour, r=2.3)
    c.text(f(4.6, 16), "hidden band, 530 nm", pos="right", gap=0, color=HIDDEN)
    c.text(f(4.6, 82), "band of the product, 640 nm", pos="right", gap=0, color=FORMED)
    c.text(f(2.15, 50), "both: 2.0 µs", pos="right", gap=0)
