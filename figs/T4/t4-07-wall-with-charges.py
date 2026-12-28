"""T4, Chapter 7: the charges that hang in the membrane."""

from _t4_07 import arrow, CHLORINE_INK, GREY, ion, page, ROUND, SALT_INK, says, SODA_INK, tint, water, words, WRONG

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-07-wall-with-charges", size=(FULL, H), aspect="auto", kind="particles",
        alt="A piece of the membrane. Two chains run along the top and the bottom, side chains hang from them and each ends in a minus sign. Between them sodium ions step from one minus to the next, from left to right. A chloride ion stands at the door on the left and turns back.")
def f(c):
    page(c, FULL, H)
    water(c, 0.2, 1.0, 2.7, 5.8, CHLORINE_INK, 0.9)
    water(c, 10.8, 1.0, 13.26, 5.8, SODA_INK, 0.92)
    water(c, 2.7, 2.5, 10.8, 4.3, SALT_INK, 0.88)
    c.polygon([(2.7, 4.3), (10.8, 4.3), (10.8, 5.8), (2.7, 5.8)], fill=tint(ROUND, 0.86), color=ROUND, width=0.8)
    c.polygon([(2.7, 1.0), (10.8, 1.0), (10.8, 2.5), (2.7, 2.5)], fill=tint(ROUND, 0.86), color=ROUND, width=0.8)
    zig = lambda y: [(2.7 + 0.2 * i, y + (0.09 if i % 2 else -0.09)) for i in range(41)] + [(10.8, y)]
    c.path(zig(5.3), color=GREY, width=1.4)
    c.path(zig(1.5), color=GREY, width=1.4)
    for k in range(6):
        for x, a, b, d in ((3.5 + 1.35 * k, 5.25, 4.35, -1), (4.1 + 1.25 * k, 1.55, 2.45, 1)):
            c.path([(x, a), (x + 0.12, a + d * 0.3), (x - 0.06, a + d * 0.6), (x, b)], color=GREY, width=1.0)
            c.circle((x, b + d * 0.1), 0.2, fill="#ffffff", color=WRONG, width=1.0)
            c.text((x, b + d * 0.1), r"\footnotesize $-$", pos="center", color=WRONG, gap=0)
    for x, y in ((3.6, 3.65), (5.2, 3.15), (6.9, 3.65), (8.4, 3.15), (10.0, 3.6)):
        ion(c, x, y, "Na")
    for a, b in (((3.92, 3.55), (4.85, 3.25)), ((5.52, 3.25), (6.55, 3.55)), ((7.22, 3.55), (8.05, 3.25)), ((8.72, 3.25), (9.65, 3.5))):
        arrow(c, [a, b], colour=SALT_INK)
    ion(c, 1.9, 3.4, "Cl")
    arrow(c, [(2.2, 3.55), (2.6, 3.7), (2.6, 4.2), (1.5, 4.4)], colour=WRONG)
    ion(c, 0.9, 2.2, "Na")
    ion(c, 0.8, 5.0, "Cl")
    ion(c, 12.0, 2.3, "OH")
    ion(c, 12.4, 4.4, "OH")
    ion(c, 11.5, 3.6, "Na")
    words(c, 6.75, 6.2, "chains of the plastic, each minus is tied to them")
    words(c, 1.4, 0.55, "salt water", colour=CHLORINE_INK)
    words(c, 6.75, 0.55, "a street of water", colour=SALT_INK)
    says(c, 13.3, 0.55, "drawn, not to scale")
