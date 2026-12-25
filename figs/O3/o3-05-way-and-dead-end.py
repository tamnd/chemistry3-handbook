"""O3, Chapter 5, fig:hid-way-and-dead-end. The pair as a station on the way, and as a car park beside it."""

from _o3 import GREY, MODELS, STRUT
from _o3_05 import a_ball, b_ball, page, pair, product, tag
from _o3_ideas import box, link

from chb.figlib import FULL, figure


@figure("o3-05-way-and-dead-end", size=(FULL, 2.2), kind="map",
        alt="Two maps. In model A the pair AB stands between A plus B and the product P. In model B the pair stands beside the way, and P comes from A plus B in one step.")
def views(c):
    page(c, FULL, 2.2)
    for k, (t, title) in enumerate((("A", "the pair is a station"), ("B", "the pair is a car park"))):
        x0 = 0.2 + 6.65 * k
        c.rounded_rect(x0, 0.35, x0 + 6.4, 4.6, 0.12, color=GREY, width=0.8)
        tag(c, t, x0 + 1.1, 5.0)
        c.text((x0 + 1.5, 5.0), STRUT + title, pos="right", gap=0)
        ink = MODELS[t]
        if t == "A":
            a, ab, p = box(c, x0 + 1.05, 2.5, 1.5, 1.0, ["", "A + B"], ink), box(c, x0 + 3.35, 2.5, 1.5, 1.0, ["", "AB"], ink), box(c, x0 + 5.5, 2.5, 1.2, 1.0, ["", "P"], ink)
        else:
            a, ab, p = box(c, x0 + 1.35, 1.35, 1.5, 1.0, ["", "A + B"], ink), box(c, x0 + 1.35, 3.6, 1.5, 1.0, ["", "AB"], ink), box(c, x0 + 5.0, 1.35, 1.2, 1.0, ["", "P"], ink)
        a_ball(c, a[0] - 0.24, a[1] + 0.2, 0.15)
        b_ball(c, a[0] + 0.24, a[1] + 0.2, 0.15)
        pair(c, ab[0], ab[1] + 0.2, 0.15)
        product(c, p[0], p[1] + 0.2, 0.15)
        link(c, a, ab, shift=0.09)
        link(c, ab, a, shift=0.09)
        link(c, ab if t == "A" else a, p, colour=ink, width=1.6)
        if t == "A":
            c.text(((a[0] + ab[0]) / 2, 2.9), "$K$")
            c.text(((ab[0] + p[0]) / 2 + 0.05, 2.9), "$k$", color=ink)
            c.text((x0 + 3.2, 1.15), STRUT + "no pair, no product", color="mutedtext")
        else:
            c.text((a[0] + 0.35, 2.45), "$K$")
            c.text(((a[0] + p[0]) / 2 + 0.05, 1.7), "$k_2$", color=ink)
            c.text((x0 + 4.1, 3.6), STRUT + "stand here, and later", color="mutedtext")
            c.text((x0 + 4.1, 3.17), STRUT + "you must come back", color="mutedtext")
