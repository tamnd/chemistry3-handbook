"""P6, Chapter 10, fig:vir-factor. The factor of a place at three temperatures."""

from _p6_10 import FACTOR, FULL, GREY, MANY, SMOOTH, exp, f_smooth, graph, page, words

from chb.figlib import figure


@figure("p6-10-factor-at-each-distance", size=(FULL, 2.9), kind="graph",
        alt="Three curves are zero up to about 0.3 nanometres, rise steeply together and have a peak at 0.391 nanometres: "
            "3.25 at 100 kelvin, 1.48 at 300 kelvin and 1.18 at 700 kelvin. Then all three go down to one.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.5, 1.3, 12.6, 6.1), (0.2, 0.9), (0, 3.5), (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), (0, 1, 2, 3), "distance $r$ / nm", "what a place counts")
    c.segment(f(0.2, 1), f(0.9, 1), color=GREY, width=0.9, dash="dashed")
    for t, dash, color, at in ((100, "solid", FACTOR, 3.25), (300, "dashed", FACTOR, 1.48), (700, "dotted", MANY, 1.18)):
        f.curve(lambda r: f_smooth(r, t) + 1, 0.2, 0.9, color=color, width=1.9, dash=dash, n=500)
        assert round(exp(SMOOTH[1] / t), 2) == at
        y = {100: 3.0, 300: 2.6, 700: 2.2}[t]
        c.segment(f(0.56, y), f(0.62, y), color=color, width=1.9, dash=dash)
        words(c, *f(0.635, y), f"{t} K, up to {at:.2f}", pos="right", color=color)
    words(c, *f(0.8, 1.2), "one", color=GREY)
