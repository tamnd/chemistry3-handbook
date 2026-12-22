"""P2, Chapter 6, fig:fas-opening. Four moments of one mixture: poured, still clear, still clear, dark blue."""

from _p2_06 import KERR, STARCH

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

RUN = KERR["t1_s"][2]                                  # s, the first of the two runs of the third mixture of 2019
assert round(RUN) == 117 and round(KERR["t2_s"][2]) == 122
W, H = 2.35, 3.0                                       # cm, one glass


def glass(c, x, y, full, blue, w=W, h=H, turn=0.0, foot=(0.0, 0.0)):
    """A glass with its lower left corner at (x, y), filled to the part `full`."""
    level = y + full * h
    c.path([(x, y), (x + w, y), (x + w, level), (x, level)], color=None, closed=True, layer=BACK,
           fill=tint(STARCH, 0.05) if blue else tint("muted", 0.88))
    c.segment((x, level), (x + w, level), color="muted", width=0.6)
    c.path([(x - 0.08, y + h + 0.05), (x, y + h - 0.05), (x, y), (x + w, y), (x + w, y + h - 0.05),
            (x + w + 0.08, y + h + 0.05)], width=1.1)


@figure("p2-06-opening", size=(FULL, 2.3), kind="drawing",
        alt="Four glasses in a row. At 0 seconds a clear liquid runs from a small glass into a glass with another clear "
            "liquid. At 60 seconds the glass is clear. At 116 seconds it is clear. At 118 seconds it is dark blue.")
def opening(c):
    step = 3.55
    for k, (words, under, blue) in enumerate((("0 s", "pour", False), ("60 s", "clear", False),
                                              ("116 s", "clear", False), ("118 s", "dark blue", True))):
        x = k * step
        glass(c, x, 0, 0.42 if k == 0 else 0.72, blue)
        c.text((x + W / 2, -0.5), words)
        c.text((x + W / 2, -1.0), under, color="muted")
    # the small glass that pours: a tilted glass with its lip above the middle of the first one
    lip, u, v = (1.25, 3.8), (0.96, -0.28), (0.28, 0.96)       # u along the side of the glass, v across it

    def p(a, b):
        return lip[0] + a * u[0] + b * v[0], lip[1] + a * u[1] + b * v[1]
    flat = 1.9 * 0.28 / 0.96                           # the surface of the liquid is level with the lip
    c.path([p(0, 0), p(1.9, 0), p(1.9, flat)], color=None, closed=True, layer=BACK, fill=tint("muted", 0.88))
    c.segment(p(0, 0), p(1.9, flat), color="muted", width=0.6)
    c.path([p(0, 0), p(1.9, 0), p(1.9, 1.25), p(0, 1.25)], width=1.1)
    c.path([(1.25, 3.8), (1.14, 3.6), (1.1, 1.26), (1.24, 1.26), (1.27, 3.6)], color=None, closed=True,
           fill=tint("muted", 0.7))
