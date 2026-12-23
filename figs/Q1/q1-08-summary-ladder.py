"""Q1, Chapter 8, fig:hli-summary-ladder. Five functions for helium as stairs, each with a small picture of what it knows."""

from _q1_08 import DIST, FIXED, FULL, INK, MANY, PUSH, SEEN, SIZE, SPLIT, SQUARE, TOTAL, cloud, electron, level, nucleus, page, text

from chb.figlib import figure

H = 3.1
STEPS = ((FIXED, "average push"), (SIZE, "size"), (SPLIT, "in and out"), (DIST, "distance"), (MANY, "50 terms"))


@figure("q1-08-summary-ladder", size=(FULL, H), kind="drawing",
        alt="Five stairs that go down from left to right, each with a small atom above it. Average push, minus 74.83 electronvolts: a small cloud. Size, minus 77.49: a wider cloud. In and out, minus 78.25: a tight cloud in a loose one. "
            "Distance, minus 78.67: a line between two electrons. 50 terms, minus 79.014. A dashed line below is the measured value, minus 79.005.")
def stairs(c):
    page(c, FULL, H)
    top, k = 4.95, 0.88                                            # cm, and cm for one eV
    y = lambda e: top + k * (e - FIXED)
    c.path([(0.2, y(SEEN)), (13.2, y(SEEN))], color=TOTAL, width=1.0, dash="dashed")
    text(c, 0.2, y(SEEN), f"measured: ${SEEN:.3f}$ eV", INK, "below right", gap=4)
    for i, (e, words) in enumerate(STEPS):
        x, h = 1.4 + 2.62 * i, y(e)
        level(c, x - 1.15, x + 1.15, h)
        text(c, x, h + 0.62, words, INK)
        text(c, x, h + 0.24, f"${e:.3f}$" if e == MANY else f"${e:.2f}$", INK)
        m = h + 1.85
        if i == 2:
            cloud(c, x, m, 1.189, 0.8, far=0.06, dark=0.75)
            cloud(c, x, m, 2.183, 0.8, far=0.1, dark=0.2, n=10, light=0.62)
        elif i < 2:
            cloud(c, x, m, 2.0 if i == 0 else 1.6875, 0.95, far=0.04, dark=0.35)
        else:
            cloud(c, x, m, 1.85, 0.95, far=0.04, dark=0.6)
        nucleus(c, x, m, r=0.08)
        if i > 2:
            a, b = (x - 0.42, m + 0.28), (x + 0.5, m - 0.12)
            c.segment(a, b, color=PUSH, width=1.2)
            for p in (a, b):
                electron(c, *p, 0.13)
