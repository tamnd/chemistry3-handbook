"""E3, Chapter 12, fig:mbc-ph-of-setting-milk. The pH of milk with a starter culture against the time, with a model through three published points."""

from _e3_12 import (
    ACID,
    BACK,
    FULL,
    GREY,
    MARK,
    PROTEIN,
    WATER,
    dot,
    figure,
    graph,
    math,
    np,
    page,
    ph_at,
    tint,
    unsplit,
    words,
)


@figure("e3-12-ph-of-setting-milk", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The pH stays near 6.4 for an hour, falls steeply between two and five hours and gets flat near 4.2. Three filled dots "
            "lie on the curve. A grey band from 5.2 to 4.6 is crossed between 3.4 and 4.9 hours. At the right a circle shows that 8 "
            "percent of the lactic acid is unsplit at four hours.")
def ph_of_setting_milk(c):
    page(c, FULL, 3.2)
    f = graph(c, (0, 10), (3.8, 7.0), (1.2, 1.3, 9.6, 7.2), [0, 2, 4, 6, 8, 10], [4, 5, 6, 7], "hours after the starter came in", "pH")
    a, b = f.P((0, 4.6)), f.P((10, 5.2))
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GREY, 0.82), color=None, layer=BACK)
    words(c, b[0] - 0.15, (a[1] + b[1]) / 2, "here the milk sets", "left")
    t = np.linspace(0, 10, 200)
    f.trace(t, ph_at(t), ACID, 2.2)
    for p in ((0, 6.38), (2.717, 5.6), (4.667, 4.67)):
        assert abs(ph_at(p[0]) - p[1]) < 0.03
        dot(c, f.P(p), r=0.12)
    now = f.P((4, ph_at(4)))
    c.circle(now, 0.2, color=PROTEIN, width=1.6, layer=MARK)
    share = float(unsplit(ph_at(4)))
    assert round(100 * share) == 8
    c.path([(now[0] + 0.25, now[1] + 0.12), (9.9, 5.35)], color=PROTEIN, width=0.9, dash="dashed")
    x, y, r = 11.5, 5.0, 1.25
    c.circle((x, y), r, fill=tint(WATER, 0.8), color=GREY, width=1.2)
    z = np.linspace(math.pi / 2, math.pi / 2 - 2 * math.pi * share, 20)
    c.polygon([(x, y), *((x + r * math.cos(u), y + r * math.sin(u)) for u in z)], fill=ACID, color=ACID, width=1.0)
    words(c, x, 6.75, "at 4 hours")
    words(c, x, 3.35, r"8 \% unsplit", color=ACID)
    words(c, x, 2.85, r"92 \% split into ions", color=WATER)
    dot(c, (3.35, 6.75), r=0.12)
    words(c, 3.6, 6.75, "published points", "right")
    c.segment((6.4, 6.75), (7.0, 6.75), color=ACID, width=2.2)
    words(c, 7.15, 6.75, "model", "right", ACID)
