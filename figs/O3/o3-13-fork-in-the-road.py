"""O3, Chapter 13: fork in the road."""

from _o3_13 import DEEP, IN, INK, OUT, Land, fork, lines, model, page, words
from chb.figlib import FULL, figure


@figure("o3-13-fork-in-the-road", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A map. The balls come from the left through a valley to a pass marked with a cross. Behind it the ground falls to "
            "the right, and a ridge begins in the middle, so that there is an upper and a lower valley, called left valley and "
            "right valley. The lines count from the pass down to minus 110.")
def fork_in_the_road(c):
    page(c, FULL, 2.75)
    m = Land(c, fork, (-0.9, 3.1), (-1.3, 1.3), (1.0, 0.85, 9.0, 5.3), DEEP)
    m.cross(0, 0)
    words(c, m(0, 0)[0], m(0, 0)[1] + 0.35, "pass, 0")
    c.arrow(m(-0.8, 0), m(-0.3, 0), color=INK, width=1.8)
    c.segment(m(0.95, 0), m(3.0, 0), color="#7A5A1E", width=1.4, dash="dashed")
    words(c, *m(2.05, 0.13), "ridge", "#7A5A1E")
    for s, t in ((1, "left valley"), (-1, "right valley")):
        words(c, *m(2.45, 0.92 * s), t, IN if s > 0 else OUT)
    lines(c, 11.75, m(0, 0.89)[1], ["floor:", "$-113$"], IN)
    lines(c, 11.75, m(0, 0)[1], ["ridge:", "$-97$"], "#7A5A1E")
    lines(c, 11.75, m(0, -0.89)[1], ["floor:", "$-113$"], OUT)
    words(c, 5.5, 0.4, "way of the reaction, in Å")
    for v in (0, 3):
        words(c, m(v, 0)[0], 0.4, str(v))
    words(c, 1.0, 6.5, "to the side, seen from above; heights in kJ/mol from the pass", pos="right")
    model(c, 13.2, 0.4)
