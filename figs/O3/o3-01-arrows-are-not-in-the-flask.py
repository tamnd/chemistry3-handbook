"""O3, Chapter 1: arrows are not in the flask."""

from _o3_01 import GREY, MODELS, flask, lines, math, measured, page, record, way, words

from chb.figlib import FULL, figure


@figure("o3-01-arrows-are-not-in-the-flask", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Three layers. Seen: a flask with a pink liquid. Measured: points for the amount of ester that falls with time, and the "
            "names of the products, ethanoate and ethanol. Drawn by us: an ester and hydroxide with curved arrows, in a dashed "
            "frame. A brace says that the first two layers are data and the third is a mechanism.")
def arrows_are_not_in_the_flask(c):
    page(c, FULL, 3.1)
    rows = (("seen", 6.0), ("measured", 3.7), ("drawn by us", 1.2))
    for k, (t, y) in enumerate(rows):
        if k < 2:
            c.rounded_rect(2.6, y - 0.95, 10.9, y + 1.0, 0.1, color=GREY, width=0.8)
        else:
            c.rounded_rect(2.6, y - 1.05, 10.9, y + 1.2, 0.1, color=MODELS["A"], width=1.0, dash="dashed")
        words(c, 2.4, y, t, "ink" if k < 2 else MODELS["A"], pos="left")
    flask(c, 4.3, 5.25, 1.5, "#F472B6")
    way(c, 5.6, 6.0, 1.2, "mutedtext")
    flask(c, 8.1, 5.25, 1.5, "#FDEFF6")
    x0, y0 = 3.2, 3.0
    c.path([(x0, y0 + 1.5), (x0, y0), (x0 + 3.4, y0)], color="ink", width=0.7)
    for t in range(7):
        measured(c, x0 + 0.1 + 0.52 * t, y0 + 1.35 * math.exp(-0.42 * t))
    words(c, x0 + 0.55, y0 + 1.4, "ester left", "mutedtext", pos="right")
    words(c, x0 + 3.45, y0, "time", "mutedtext", pos="right")
    lines(c, 9.35, 3.75, ["at the end:", "ethanoate", "and ethanol"])
    record(c, "hydroxide-and-ethyl-acetate", 1, 2.7, 1.25, wide=8.1, bond=0.72)
    c.brace((11.1, 7.0), (11.1, 2.75), "", math=False)
    c.brace((11.1, 2.4), (11.1, 0.15), "", math=False)
    words(c, 11.5, 4.87, "data", pos="right")
    words(c, 11.5, 1.27, "mechanism", MODELS["A"], pos="right")
