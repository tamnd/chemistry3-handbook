"""O3, Chapter 1: two fates of a model."""

from _o3_01 import LEFT_OVER, MODELS, RULED_OUT, box, cross, lines, link, page, way, words

from chb.figlib import FULL, figure


@figure("o3-01-two-fates-of-a-model", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A model goes into one test. If the forbidden thing has happened, the upper arrow leads to the box ruled out, and the "
            "way ends there with a cross. If it has not happened, the lower arrow leads to the box left, and an arrow goes on to "
            "the next test. No box has the word proved.")
def two_fates_of_a_model(c):
    page(c, FULL, 2.0)
    a = box(c, 1.35, 2.55, 2.0, 1.0, "model", MODELS["A"], strong=True)
    b = box(c, 4.75, 2.55, 2.3, 1.0, ["one test"], strong=True)
    u = box(c, 9.35, 4.0, 2.4, 0.95, "ruled out", RULED_OUT, strong=True)
    v = box(c, 9.35, 1.1, 2.4, 0.95, "left", LEFT_OVER, strong=True)
    w = box(c, 12.4, 1.1, 1.75, 1.0, ["next", "test"])
    link(c, a, b)
    c.path([(5.95, 2.85), (6.5, 4.0), (8.1, 4.0)], color=RULED_OUT, width=1.0, arrow="->")
    c.path([(5.95, 2.25), (6.5, 1.1), (8.1, 1.1)], color=LEFT_OVER, width=1.0, arrow="->")
    link(c, v, w)
    lines(c, 6.35, 4.68, ["the forbidden thing", "has happened"], "mutedtext")
    lines(c, 6.35, 0.42, ["it has not happened"], "mutedtext")
    cross(c, 11.0, 4.0)
    words(c, 11.3, 4.0, "the way ends", RULED_OUT, pos="right")
