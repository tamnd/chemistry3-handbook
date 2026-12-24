"""O2, Chapter 5, fig:acy-two-hills. Two roads over two hills. The first hill is the same, and the second one decides who goes forward."""

import math

from _o2_05 import IN, OUT, move, np, page, words

from chb.figlib import BACK, FULL, figure

H = 2.6


def road(c, x0, tops, words_below):
    """Levels at the places of xs: start, hill 1, middle, hill 2, end. The heights are chosen for the eye."""
    xs = [x0 + t for t in (0.3, 1.7, 2.9, 4.1, 5.5)]
    pts = [(xs[0] - 0.25, tops[0])]
    for i in range(4):
        a, b = xs[i] + (0.25 if i == 0 else 0), xs[i + 1] - (0.25 if i == 3 else 0)
        for u in np.linspace(0, 1, 40):
            pts.append((a + u * (b - a), tops[i] + (tops[i + 1] - tops[i]) * (1 - math.cos(math.pi * u)) / 2))
    pts.append((xs[4] + 0.25, tops[4]))
    c.path([(x0 - 0.25, 0.75), (x0 - 0.25, 6.1)], color="ink", width=0.6, arrow="->", layer=BACK)
    c.path([(x0 - 0.25, 0.75), (x0 + 6.05, 0.75)], color="ink", width=0.6, arrow="->", layer=BACK)
    c.curve(pts)
    for i, t in ((0, "start"), (2, "middle"), (4, "end")):
        words(c, xs[i], tops[i] - 0.32, t)
    move(c, "A", xs[1], tops[1] + 0.42)
    move(c, "L", xs[3], tops[3] + 0.42)
    words(c, x0 + 2.9, 0.35, words_below)
    return xs


@figure("o2-05-two-hills-one-valley-acyl", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two energy profiles side by side, drawn and not measured. Both start at the same height and have the same first hill, move A, and a valley called middle. "
            "Left: the second hill, move L, is lower than the first; a thick arrow leads forward and a thin one back. Right: the second hill is higher than the "
            "first; a thick arrow leads back and a thin one forward.")
def hills(c):
    page(c, FULL, H)
    left = (2.2, 4.7, 3.1, 3.75, 1.35)
    right = (2.2, 4.7, 3.1, 5.35, 1.35)
    for x0, tops, t, go in ((0.45, left, "most middles go forward", True), (7.25, right, "most middles turn back", False)):
        xs = road(c, x0, tops, t)
        y = tops[2] + 0.62
        fat, thin = (1.8, 0.7) if go else (0.7, 1.8)
        c.path([(xs[2] + 0.08, y), (xs[2] + 0.6, y)], color=OUT, width=fat, arrow="->")
        c.path([(xs[2] - 0.08, y), (xs[2] - 0.6, y)], color=IN, width=thin, arrow="->")
        c.path([(xs[1], tops[1]), (xs[3], tops[1])], color="muted", width=0.5, dash="dashed", layer=BACK)
    words(c, 0.35, 6.3, "$E$", pos="right")
    words(c, 13.4, 6.3, "drawn, not measured", "muted", "left")
