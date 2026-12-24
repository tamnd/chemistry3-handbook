"""S15, Chapter 9, fig:mlr-flask-with-a-mark. A photograph of a measuring flask for 100 mL."""

from _s15 import MARK, page
from _s15_09 import words

from chb.figlib import FULL, LABEL, figure, photo


@figure("s15-09-flask-with-a-mark", size=(FULL, 3.3), kind="photograph",
        alt="A photograph of a glass flask with a round body and a long thin neck. A blue ring goes round the neck, and 100 ml is printed on the body. A white stopper closes it.")
def f(c):
    page(c, FULL, 3.3)
    wide, x0, y0 = 5.0, 0.9, 8.25
    photo.show(c, photo.read("photos/measuring-flask"), width=wide, at=(x0, y0), credit=False)
    k = wide / 600                                # the places are read in a copy that is 600 pixels wide
    for px, py, y, lines in ((358, 40, 7.7, ["the stopper, for mixing"]), (326, 362, 5.6, ["the blue ring:", "up to here it is 100 mL"]),
                             (324, 460, 4.1, ["the thin neck:", "one drop too many shows"]), (408, 700, 2.2, ["the body:", "here is most of the liquid"])):
        c.path([(x0 + px * k, y0 - py * k), (6.4, y0 - py * k), (6.95, y)], color=MARK, width=1.0, layer=LABEL)
        words(c, 7.1, y + 0.21 * (len(lines) - 1), lines, pos="right", gap=0)
    c.text((x0, 0.35), "photo: Lucasbosch, CC BY-SA 3.0, made smaller", pos="right", gap=0, size="footnotesize", color="mutedtext")
