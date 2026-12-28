"""O3, front matter: five ideas from Volumes O1, O2 and P4 on one page."""

import math

from _o3 import bent
from _o3_01 import record, way
from _o3_14_draw import CENTRE, FULL, GREY, IN, OUT, figure, page, words
from _o3_02_draw import frame


def curve(c, f, x0, x1, ink, **kw):
    c.path([(x0 + (x1 - x0) * k / 80, f(k / 80)) for k in range(81)], color=ink, width=1.6, **kw)


@figure("o3-00-one-page", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Five fields. One: a curved arrow from a pair of electrons to a carbon atom means a pair on its way. Two: an energy curve with two "
            "hills, the tops are transition states and the dip between them is an intermediate. Three: hydroxide comes to an ester, four "
            "partners sit on one carbon atom for a moment, then the alcohol part leaves. Four: the amount of a hidden substance rises soon to a low level "
            "and stays there, made is used up. Five: a height of 87 kilojoules per mole is a half-life of about three minutes, and 5.7 more is ten times slower.")
def one_page(c):
    page(c, FULL, 3.6)
    top = 9.0
    frame(c, 0.1, 6.0, 4.5, top)
    frame(c, 4.75, 6.0, 13.45, top)
    frame(c, 0.1, 2.95, 13.45, 5.8)
    frame(c, 0.1, 0.1, 6.6, 2.75)
    frame(c, 6.85, 0.1, 13.45, 2.75)
    for x, y, t in ((0.3, 8.7, "1. An arrow is a pair"), (4.95, 8.7, "2. A step is a hill"), (0.3, 5.5, "3. In, stay, out"), (0.3, 2.45, "4. Made = used up"), (7.05, 2.45, "5. A rate is a height")):
        words(c, x, y, t, pos="right")

    c.circle((1.1, 7.2), 0.32, fill="white", color=IN, width=1.2)
    words(c, 1.1, 7.2, "B", IN)
    for s in (-1, 1):
        c.circle((1.55, 7.2 + 0.1 * s), 0.045, fill=IN, color=IN, width=0.4)
    c.circle((3.4, 7.2), 0.32, fill="white", color=CENTRE, width=1.2)
    words(c, 3.4, 7.2, "C", CENTRE)
    bent(c, (1.68, 7.3), (3.02, 7.35), 0.42)
    words(c, 2.3, 6.4, "from the pair to its place", "mutedtext")

    hills = lambda t: 6.75 + 1.35 * math.exp(-((t - 0.27) / 0.085) ** 2) + 1.0 * math.exp(-((t - 0.68) / 0.085) ** 2) + 0.32 / (1 + math.exp(-(t - 0.4) * 60)) - 0.75 / (1 + math.exp(-(t - 0.75) * 30))
    curve(c, hills, 5.4, 12.9, "ink")
    words(c, 5.4 + 7.5 * 0.35 + 0.0, 8.25, "transition state", OUT, "right")
    words(c, 5.4 + 7.5 * 0.475, 6.68, "intermediate", CENTRE)
    words(c, 5.6, 6.4, "start", "mutedtext")
    words(c, 12.35, 6.85, "end", "mutedtext")

    record(c, "hydroxide-and-ethyl-acetate", 1, 0.3, 4.2, wide=4.4, bond=0.52)
    way(c, 4.75, 4.2, 0.55)
    record(c, "hydroxide-and-ethyl-acetate", 2, 5.4, 4.2, wide=2.7, bond=0.52)
    way(c, 8.2, 4.2, 0.55)
    record(c, "hydroxide-and-ethyl-acetate", 3, 8.85, 4.2, wide=4.4, bond=0.52)

    x0, y0 = 0.75, 0.65
    c.path([(x0, 2.1), (x0, y0), (6.2, y0)], color="ink", width=0.7)
    curve(c, lambda t: y0 + 1.3 * math.exp(-0.45 * t), x0, 6.1, GREY)
    curve(c, lambda t: y0 + 0.25 * (1 - math.exp(-22 * t)) * math.exp(-0.45 * t), x0, 6.1, OUT)
    words(c, 2.6, 1.95, "what you began with", GREY, "right")
    words(c, 1.35, 1.17, "hidden substance", OUT, "right")
    words(c, 6.2, 0.36, "time", "mutedtext", "left")

    a, b = 8.0, 12.8
    c.arrow((a - 0.4, 0.95), (b + 0.3, 0.95), color="ink", width=0.8)
    for x, up, down in ((8.35, "87 kJ/mol", "3 min"), (11.75, "92.7 kJ/mol", "30 min")):
        c.segment((x, 0.85), (x, 1.05), color="ink", width=1.2)
        words(c, x, 1.32, up)
        words(c, x, 0.55, down, CENTRE)
    c.arrow((8.5, 1.72), (11.6, 1.72), color=OUT, width=0.9)
    words(c, 10.05, 2.0, r"$+5.7$ kJ/mol: ten times slower", OUT)
