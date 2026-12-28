"""T4, Chapter 6, Section 5. Trioxide over water and over strong acid."""

from _t4_06 import COOL, FULL, GREY, RIGHT, WATER, WRONG, cross, figure, hook, page, pt, rect, tint, words

H = 2.8


@figure("t4-06-why-not-water", size=(FULL, H), kind="particles",
        alt="Two vessels. On the left, marked with a cross, water with many water molecules in the gas above it. Sulfur trioxide meets them in the gas, small drops of fog form, and the fog leaves at the top. On the right, marked with a hook, strong acid with no water vapour above it. The sulfur trioxide goes straight into the liquid.")
def way(c):
    page(c, FULL, H)
    for x0, good in ((0.6, False), (7.4, True)):
        x1 = x0 + 5.4
        ink = "#8F5B00" if good else WATER
        rect(c, x0, 0.9, x1, 2.4, colour=None, width=0, fill=tint(ink, 0.7))
        c.segment((x0, 2.4), (x1, 2.4), color=ink, width=1.3)
        c.path([(x0, 5.6), (x0, 0.9), (x1, 0.9), (x1, 5.6)], color="ink", width=1.4)
        words(c, x0 + 2.7, 1.65, "strong acid, nearly no water" if good else "water")
        words(c, x0 + 2.9, 6.6, "the gas meets strong acid" if good else "the gas meets water")
        (hook if good else cross)(c, x0 + 0.25, 6.6)
        if good:
            for x, t in ((1.0, 20), (2.7, 60), (4.3, 5)):
                pt.molecule(c, (x0 + x, 4.7), "SO3", r=0.22, turn=t)
                c.arrow((x0 + x, 4.0), (x0 + x, 2.55), width=1.3)
            words(c, x0 + 2.7, 0.45, "It goes into the liquid.", colour=RIGHT)
        else:
            for x, y, t in ((0.5, 3.0, 10), (1.6, 3.3, 70), (2.6, 2.9, 40), (3.7, 3.2, 120), (4.8, 2.95, 20)):
                pt.molecule(c, (x0 + x, y), "H2O", r=0.18, turn=t)
            for x, t in ((0.8, 20), (4.6, 60)):
                pt.molecule(c, (x0 + x, 4.9), "SO3", r=0.22, turn=t)
            for k in range(26):
                c.circle((x0 + 1.7 + 1.9 * (0.618 * k % 1), 3.8 + 0.08 * k), 0.055, color=GREY, width=0.8, fill=tint(GREY, 0.3))
            c.arrow((x0 + 4.0, 5.3), (x0 + 4.0, 6.15), width=1.3)
            words(c, x0 + 2.7, 0.45, "Fog forms and leaves.", colour=WRONG)
