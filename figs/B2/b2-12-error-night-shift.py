"""B2, Chapter 12: a day of a leaf. The numbers are invented."""

import math

from _b2_12 import GREY, LEAF, SUN, graph, page, words

from chb.figlib import BACK, FULL, figure

H = 3.0
TOP, BREATH = 50, 5


def gross(t):
    return TOP * math.sin(math.pi * (t - 6) / 12) if 6 < t < 18 else 0.0


ZERO = 6 + 12 / math.pi * math.asin(BREATH / TOP)
assert round(60 * (ZERO - 6)) == 23


@figure("b2-12-error-night-shift", size=(FULL, H), aspect="auto", kind="graph",
        alt="CO2 against the hours of a day. The green curve rises from zero at 6 o'clock to 50 at noon and falls back to zero at 18 o'clock. The grey line is flat at -5 all day and all night. "
            "The black line is their sum: -5 at night, 45 at noon. It crosses zero shortly after 6 and shortly before 18.")
def night(c):
    page(c, FULL, H)
    f = graph(c, (0, 24), (-15, 60), (1.35, 1.2, 13.1, 6.7), (0, 6, 12, 18, 24), (0, 20, 40, 60), "hour of the day", "CO₂ into the leaf, µmol for each m² and second", xl=("0", "6", "12", "18", "24"))
    for a, b in ((0, 6), (18, 24)):
        c.polygon([f(a, -15), f(b, -15), f(b, 60), f(a, 60)], fill="#E9EBEF", color="#E9EBEF", width=0.1, layer=BACK)
    c.segment(f(0, 0), f(24, 0), color="ink", width=0.9)
    hours = [k / 8 for k in range(193)]
    c.path([f(t, gross(t)) for t in hours if 6 <= t <= 18], color=LEAF, width=2.2)
    c.segment(f(0, -BREATH), f(24, -BREATH), color=GREY, width=1.6, dash="dashed")
    c.path([f(t, gross(t) - BREATH) for t in hours], color="ink", width=1.6)
    for t in (ZERO, 24 - ZERO):
        c.circle(f(t, 0), 0.1, fill="white", color="ink", width=1.4)
    words(c, *f(12, 54), "taken in", LEAF)
    words(c, *f(12, 30), "what a")
    words(c, *f(12, 26), "meter sees")
    words(c, *f(12, -10), "breathing", GREY)
    words(c, *f(3, 50), "night", "mutedtext")
    words(c, *f(21, 50), "night", "mutedtext")
    words(c, *f(7.0, 50), "day", SUN)
