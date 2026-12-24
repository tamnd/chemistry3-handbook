"""P6, Chapter 5, fig:stp-error. The heat of nitrogen: each motion gets its share (wrong), and the count."""

from _p6_05 import ENERGY, FULL, GREY, MANY, R, SMALL, STORE, THETA_V, WAY, ROOM, hatch, page, rect, shaking, words

from chb.figlib import figure


@figure("p6-05-error-all-share-alike", size=(FULL, 2.6), kind="graph",
        alt="Two bars. Wrong: flying 12.5, turning 8.3 and shaking 8.3, together 29.1, crossed out. Right: flying 12.5, turning "
            "8.3 and shaking 0.01, together 20.8 joules per kelvin and mole. A mark at 20.8 is the table.")
def f(c):
    page(c, FULL, 2.6)
    k, x0 = 0.28, 3.3
    real = R * shaking(THETA_V["N2"], ROOM)
    assert real < 0.02
    for y, name, shake, note in ((4.55, "each gets its share", R, "29.1"), (2.35, "count the steps", real, "20.8")):
        words(c, 0.3, y + 0.2, "wrong" if shake == R else "right", pos="right", color=ENERGY if shake == R else WAY)
        words(c, 0.3, y - 0.25, name, pos="right", size=SMALL, color=GREY)
        x = x0
        for v, s, color in ((1.5 * R, "flying", WAY), (R, "turning", MANY), (shake, "shaking", ENERGY)):
            if v > 1:
                rect(c, x, y - 0.45, x + k * v, y + 0.45, color=color, fill=color, k=0.75)
                if s == "turning":
                    hatch(c, x, y - 0.45, x + k * v, y + 0.45, color=color)
                    rect(c, x + k * v / 2 - 0.62, y - 0.2, x + k * v / 2 + 0.62, y + 0.2, color=None, fill="#FFFFFF", k=0.0, width=0.0)
                words(c, x + k * v / 2, y, s, color=color)
            x += k * v
        words(c, x + 0.2, y, note, pos="right")
        if shake == R:
            for u in (0, 1):                                 # a cross with a gap in the middle, where the word stands
                for v in (-1, 1):
                    p = (x - k * R * u, y + 0.45 * v)
                    c.segment(p, (p[0] + 0.27 * k * R * (2 * u - 1), p[1] - 0.27 * 0.9 * v), color="ink", width=1.6)
        else:
            words(c, x + 1.05, y, "the shaking: 0.01", pos="right", size=SMALL, color=ENERGY)
    a = x0 + k * 20.81
    c.segment((a, 1.2), (a, 5.5), color=STORE, width=1.0, dash="dashed")
    words(c, a, 0.85, "the table: 20.8", size=SMALL, color=STORE)
    c.segment((x0, 1.2), (x0, 5.5), width=0.9)
    words(c, 13.1, 6.1, "$C_V$ of nitrogen at 25 °C in J/(K mol)", pos="left", size=SMALL, color=GREY)
