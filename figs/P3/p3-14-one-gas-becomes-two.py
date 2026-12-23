"""P3, Chapter 14, fig:cou-one-gas-becomes-two. The gas before and after, for a metal and for carbon."""

from _p3_14 import (
    CARBON,
    FULL,
    METAL,
    OXYGEN,
    PAY,
    SUM,
    UP,
    co,
    co2,
    figure,
    o2,
    page,
    solid,
    words,
)

H = 3.3
ROWS = (("a metal", "rises", 0.5, "$-202$", UP), ("carbon to $\\mathrm{CO_2}$", "stays flat", 0.0, "$+3$", "#374151"), ("carbon to $\\mathrm{CO}$", "falls", -0.45, "$+178$", PAY))
assert SUM


@figure("p3-14-one-gas-becomes-two", size=(FULL, H), kind="particles",
        alt="Three rows, each with a solid and its gas before and after. A metal and one molecule of oxygen become a solid oxide with no gas; the entropy falls by 202 joules per kelvin and the line rises. Carbon and one oxygen become one carbon "
            "dioxide; the entropy changes by 3 and the line is flat. Carbon and one oxygen become two carbon monoxide; the entropy grows by 178 and the line falls.")
def gas(c):
    page(c, FULL, H)
    for x, t in ((3.6, "before"), (7.5, "after"), (10.5, "$\\Delta S^\\circ$, J/K"), (12.5, "the line")):
        words(c, (x, 8.05), t, colour="mutedtext")
    for j, (title, line, tilt, change, colour) in enumerate(ROWS):
        y = 6.5 - 2.5 * j
        if j:
            c.segment((0.1, y + 1.27), (13.3, y + 1.27), color="light", width=0.8)
        words(c, (0.1, y), title, pos="right")
        if j == 0:
            solid(c, (3.0, y - 0.7), ["mm"], {"m": METAL}, 0.17)
            solid(c, (7.3, y - 0.7), ["mo", "om"], {"m": METAL, "o": OXYGEN}, 0.17)
        else:
            solid(c, (2.7, y - 0.85), ["cccc", "cccc"], {"c": CARBON}, 0.17)
            solid(c, (6.6, y - 0.85), ["cccc", "ccc" if j == 1 else "cc"], {"c": CARBON}, 0.17)
        o2(c, (3.9, y + 0.55), 0.17, 0.4)
        if j == 1:
            co2(c, (7.7, y + 0.55), 0.17, 0.3)
        if j == 2:
            co(c, (7.1, y + 0.45), 0.17, 0.6)
            co(c, (8.1, y + 0.7), 0.17, -0.5)
        c.arrow((4.85, y), (5.85, y), width=1.2)
        words(c, (10.5, y), change, colour=colour)
        c.segment((12.0, y - tilt / 2), (13.0, y + tilt / 2), color=colour, width=2.2)
        words(c, (12.5, y - 0.65), line, size="footnotesize", colour=colour)
