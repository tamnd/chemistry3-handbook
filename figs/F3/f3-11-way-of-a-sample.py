"""F3, Chapter 11, fig:man-way-of-a-sample. From one heap of powder over the bottles and the post to a report."""

from _f3_11 import IN, OUT, bottle, house, tint

from chb.figlib import FULL, figure

POWDER = tint("ink", 0.72)


@figure("f3-11-way-of-a-sample", size=(FULL, 1.95), kind="drawing",
        alt="Five pictures in a row with arrows between them: a heap, bottles filled from it, a parcel, a house with a flask, and a sheet with a "
            "number. Under the arrows stands what can go wrong: badly mixed, bottles differ, a bottle gets damp, the laboratory has its own "
            "error, a slip of the pen.")
def way_of_a_sample(c):
    xs = (0.55, 1.95, 3.35, 4.75, 6.1)
    c.path([(xs[0] - 0.55, 0), (xs[0] - 0.3, 0.45), (xs[0], 0.68), (xs[0] + 0.3, 0.45), (xs[0] + 0.55, 0)], closed=True, width=0.8, fill=POWDER,
           smooth=False)
    for k in (-1, 0, 1):
        bottle(c, xs[1] + 0.33 * k, 0, 0.27, 0.62, POWDER)
    c.path([(xs[2] - 0.4, 0), (xs[2] + 0.4, 0), (xs[2] + 0.4, 0.55), (xs[2] - 0.4, 0.55)], closed=True, width=0.9, fill=tint("#8A5A00", 0.75))
    c.segment((xs[2] - 0.4, 0.3), (xs[2] + 0.4, 0.3), width=0.6)
    c.segment((xs[2], 0), (xs[2], 0.55), width=0.6)
    house(c, xs[3], 0, 0.95, 0.85, color=IN, fill=tint(IN, 0.88))
    c.path([(xs[3] - 0.06, 0.46), (xs[3] - 0.06, 0.3), (xs[3] - 0.2, 0.05), (xs[3] + 0.2, 0.05), (xs[3] + 0.06, 0.3), (xs[3] + 0.06, 0.46)], width=0.8)
    c.path([(xs[4] - 0.3, 0), (xs[4] + 0.3, 0), (xs[4] + 0.3, 0.78), (xs[4] - 0.3, 0.78)], closed=True, width=0.8, fill="white")
    for y in (0.6, 0.48):
        c.segment((xs[4] - 0.2, y), (xs[4] + 0.2, y), color="muted", width=0.5)
    c.text((xs[4], 0.2), "141", pos="center", color=IN)
    for x, name in zip(xs, ("one heap", "bottles", "post", "laboratory", "report"), strict=True):
        c.text((x, 0.95), name, pos="above", gap=0)
    for k, words in enumerate((("badly", "mixed"), ("bottles", "differ"), ("damp or", "too warm"), ("a slip of", "the pen"))):
        half = (0.6, 0.55, 0.52, 0.55, 0.35)
        a, b = xs[k] + half[k], xs[k + 1] - half[k + 1]
        c.arrow((a, 0.28), (b, 0.28), color=OUT, width=1.0)
        for i, w in enumerate(words):
            c.text(((a + b) / 2, -0.28 - 0.19 * i), w, pos="center", size="footnotesize", color=OUT)
    c.text((xs[3], -0.72), "its own error,", pos="center", size="footnotesize", color=OUT)
    c.text((xs[3], -0.91), "and that of the repeat", pos="center", size="footnotesize", color=OUT)
