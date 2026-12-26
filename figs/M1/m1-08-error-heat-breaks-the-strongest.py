"""M1, Chapter 8, fig:cei-error-strongest. Two ladders of energy: a bond in the middle, and a unit from a living end."""

from _m1_08 import FULL, HEAT, HOT, RIGHT, W, WRONG, cross, figure, free, hook, page, panel, strand, words

FULL_PRICE, UNIT = 347, round(HEAT["methyl methacrylate"][0])
assert UNIT == 54


@figure("m1-08-error-heat-breaks-the-strongest", size=(FULL, 2.6), kind="energy-profile",
        alt="Two ladders with the same scale. Left, marked wrong: a whole chain below and two pieces far above, 347 kilojoules higher. Right, marked right: a chain with a living end below and the same chain one unit shorter with a free monomer, only 54 kilojoules higher.")
def f(c):
    page(c, FULL, 2.6)
    k, y0, half = 0.0098, 1.45, W / 2
    for x0, price, colour, mark, top in ((0.1, FULL_PRICE, WRONG, cross, "a bond in the middle"), (half + 0.05, UNIT, RIGHT, hook, "a unit from a living end")):
        panel(c, x0 + 0.05, 0.1, x0 + half - 0.2, 6.5)
        mark(c, x0 + 0.5, 6.05)
        words(c, x0 + 0.9, 6.05, top, pos="right")
        y1 = y0 + k * price
        c.segment((x0 + 0.4, y0), (x0 + 2.9, y0), color="ink", width=1.7)
        c.segment((x0 + 3.5, y1), (x0 + 6.2, y1), color="ink", width=1.7)
        c.segment((x0 + 2.9, y0), (x0 + 6.2, y0), color="muted", width=0.7, dash="dashed")
        x = x0 + 3.2 if price > 100 else x0 + 3.2
        c.arrow((x, y0), (x, y1), color=HOT, width=1.5)
        words(c, x - 0.15, y0 + max(0.5 * k * price, 0.4), f"{price} kJ/mol", HOT, "left")

        def zig(a, n, y):
            return [(a + 0.26 * j, y + (0.11 if j % 2 else 0)) for j in range(n)]
        if price > 100:
            strand(c, zig(x0 + 0.55, 9, y0 - 0.42), "xx", 0.1)
            strand(c, zig(x0 + 3.7, 4, y1 + 0.28), "x*", 0.1)
            strand(c, zig(x0 + 5.1, 4, y1 + 0.28), "*x", 0.1)
        else:
            strand(c, zig(x0 + 0.55, 9, y0 - 0.42), "x*", 0.1)
            strand(c, zig(x0 + 3.65, 8, y1 + 0.28), "x*", 0.1)
            free(c, (x0 + 5.95, y1 + 0.55))
