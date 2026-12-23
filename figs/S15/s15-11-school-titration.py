"""S15, Chapter 11, fig:bur-school-titration. What a class sees: the burette, the flask on white paper, and people with covered eyes."""

from _s15 import COUNTS, MARK, TWO, page
from _s15_11 import burette, flask, head, words

from chb.figlib import FULL, figure, tint


@figure("s15-11-school-titration", size=(FULL, 3.2), kind="drawing",
        alt="A table with a burette in a stand and a flask under it on white paper. On the left stands a teacher, on the right two pupils. All three wear safety glasses. One pupil has the eyes at the height of the liquid in the tube, and the other one looks at the flask.")
def f(c):
    page(c, FULL, 3.2)
    y, x = 1.3, 6.4
    c.path([(3.9, y - 0.2), (9.0, y - 0.2), (9.0, y), (3.9, y)], closed=True, width=0.9, fill=tint("ink", 0.8))
    for u in (4.2, 8.7):
        c.segment((u, y - 0.2), (u, 0.15), width=1.6)
    c.path([(5.4, y), (7.5, y), (7.5, y + 0.07), (5.4, y + 0.07)], closed=True, width=0.6, fill="white")
    c.segment((4.9, y), (4.9, 7.7), width=2.2, color="muted")
    flask(c, x, y + 0.08, 0.75, 0.8)
    at = burette(c, x, 2.9, 3.2, 12.0, w=0.42, s=0.9, numbers=(0, 50))
    c.segment((4.9, at(30)), (x - 0.21, at(30)), width=1.6, color="muted")
    head(c, 2.2, 5.2, 0.55, to=1, colour=MARK)
    head(c, 9.4, at(12.0) - 0.1, 0.5, colour=TWO)
    head(c, 11.6, 3.35, 0.5, colour=COUNTS)
    c.arrow((8.75, at(12.0)), (x + 0.35, at(12.0)), color=MARK, width=1.0, dash="dashed")
    c.arrow((10.9, 3.3), (7.35, 2.1), color=MARK, width=1.0, dash="dashed")
    words(c, 2.2, 2.9, ["the teacher"])
    words(c, 11.9, at(12.0) + 0.25, ["looks at", "the level"])
    words(c, 11.6, 1.25, ["looks at", "the colour"])
