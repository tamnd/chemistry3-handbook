"""P6, Chapter 10, fig:vir-three-from-nine. The nine points with the curve of the well."""

from _p6_10 import FACTOR, FULL, GREY, NINE, SMALL, arrow, graph, measured, page, well, words

from chb.figlib import figure


@figure("p6-10-three-numbers-from-nine", size=(FULL, 2.9), kind="graph",
        alt="The nine measured dots of argon from 100 to 700 kelvin. A line for the valley with straight walls goes through "
            "all of them. Three marks say what each part of the curve tells: the cold end depth and width, the zero the "
            "depth, the hot end the size.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.6, 1.3, 12.7, 6.2), (0, 750), (-200, 40), range(0, 701, 100), (-200, -150, -100, -50, 0), "temperature / K", "$B(T)$ / (cm³/mol)")
    c.segment(f(0, 0), f(750, 0), color=GREY, width=0.8, dash="dashed")
    f.curve(well, 95, 740, color=FACTOR, width=1.8, n=400)
    measured(c, [f(t, b) for t, b in NINE], r=0.09)
    words(c, *f(125, -165), "cold end: depth and width apart", pos="right")
    words(c, *f(330, -62), "zero: depth, for a known width", pos="right")
    arrow(c, f(405, -52), f(409, -6), color=GREY)
    words(c, *f(745, 32), "hot end: size", pos="left")
    words(c, *f(400, -110), "line: well with 0.307 nm, 1.70 and 93 K", pos="right", size=SMALL, color=FACTOR)
