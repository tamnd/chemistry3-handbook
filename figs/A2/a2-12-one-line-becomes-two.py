"""A2, Chapter 12, fig:hnd-one-becomes-two. One doublet before the helper, and two doublets with the areas 75 and 25 after it."""

from _a2_12 import FULL, PROTON, STEP, Sheet, curve, figure, page, words

MHZ = 400.0
BEFORE, AFTER = 1.215, ((1.325, 75), (1.235, 25))         # ppm and shares, invented
LEFT, RIGHT_ = 1.40, 1.14


def doublet(at, area):
    return [(at * MHZ + s * STEP / 2, area / 2) for s in (-1, 1)]


@figure("a2-12-one-line-becomes-two", size=(FULL, 2.75), aspect="auto", kind="spectrum",
        alt="Two sheets over one axis from 1.40 to 1.14 ppm. Above, before the helper, one doublet at 1.215 ppm with the area 100. Below, after the helper, a large doublet at "
            "1.325 ppm with the area 75 and a small one at 1.235 ppm with the area 25. All steps are equal.")
def becomes(c):
    page(c, FULL, 2.75)
    top = Sheet(c, (0.4, 13.0, 4.55, 6.6), LEFT, RIGHT_, None, (), "", PROTON, mark=False)
    low = Sheet(c, (0.4, 13.0, 1.45, 3.75), LEFT, RIGHT_, None, (), "shift of the proton in ppm", PROTON, mark=False)
    for t in (1.40, 1.35, 1.30, 1.25, 1.20, 1.15):
        c.tick((low.x(t), 1.45), (0, 1), length=5)
        c.label((low.x(t), 1.45), f"{t:.2f}", pos="below", size="footnotesize", gap=3.4, tick=True)
    most = 50.0
    one = doublet(BEFORE, 100)
    both = [q for at, share in AFTER for q in doublet(at, share)]
    for s, y0, lines in ((top, 4.55, one), (low, 1.45, both)):
        curve(c, lambda hz, s=s: s.x(hz / MHZ), y0, 1.75, lines, RIGHT_ * MHZ, LEFT * MHZ, 1.0, most)
    words(c, top.x(BEFORE), 4.55 + 1.75 + 0.3, "100", PROTON)
    for at, share in AFTER:
        words(c, low.x(at), 1.45 + 1.75 * share / 100 + 0.3, str(share), PROTON)
    words(c, 0.5, 6.2, "before the helper", pos="right")
    words(c, 0.5, 5.78, "both hands together", "mutedtext", pos="right")
    words(c, 9.9, 3.1, "after the helper", pos="right")
    words(c, 9.9, 2.68, "two products", "mutedtext", pos="right")
