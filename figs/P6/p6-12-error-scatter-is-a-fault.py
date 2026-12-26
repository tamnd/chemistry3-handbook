"""P6, Chapter 12, fig:ups-scatter. Where scatter comes from: only from the instrument, or from the thing itself."""

from _p6_12 import ENERGY, FULL, GREY, MARK, SMALL, WAY, arrow, cos, cross, invented, page, radians, sin, tint, words

from chb.figlib import figure


@figure("p6-12-error-scatter-is-a-fault", size=(FULL, 2.5), kind="drawing",
        alt="Left, crossed out: a dial with a trembling hand looks at a thing that holds still. Right: a dial with a steady hand "
        "looks at a thing that goes up and down by itself. Under both the same scattered row of rings, marked as invented.")
def f(c):
    page(c, FULL, 2.5)
    v = (0.1, -0.35, 0.3, 0.05, -0.2, 0.45, -0.1, 0.2, -0.4, 0.15)
    for i, (s, t) in enumerate((("the thing holds still", "the instrument trembles"),
                                 ("the thing wobbles", "the instrument is good"))):
        x = 0.4 + 6.9 * i
        words(c, x + 1.3, 5.95, t)
        words(c, x + 4.6, 5.95, s)
        m = (x + 1.3, 3.7)
        c.circle((m[0], m[1] + 0.45), 0.95, width=1.3, fill="white")
        for a in ((62, 90, 118) if i == 0 else (90,)):
            c.segment((m[0], m[1] + 0.1), (m[0] + 0.95 * cos(radians(a)), m[1] + 0.1 + 0.95 * sin(radians(a))), 
                      color=ENERGY if i == 0 else "ink", width=1.6)
        for dy, k in ((-0.55, 0.8), (0.55, 0.8), (0, 0.3)) if i else ((0, 0.3),):
            c.circle((x + 4.6, 4.15 + dy), 0.28, color=WAY, width=1.0, fill=tint(WAY, k), layer=MARK)
        if i:
            arrow(c, (x + 5.2, 3.6), (x + 5.2, 4.75), color=WAY, width=1.4)
        c.segment((x, 1.6), (x + 5.9, 1.6), color=GREY, width=0.8, dash="dashed")
        invented(c, [(x + 0.35 + 0.58 * j, 1.6 + 1.1 * u) for j, u in enumerate(v)])
        words(c, x + 5.9, 0.7, "invented", pos="left", size=SMALL, color=GREY)
    cross(c, 0.5, 2.6, 6.1, 5.4)
