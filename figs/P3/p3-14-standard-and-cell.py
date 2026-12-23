"""P3, Chapter 14, fig:cou-standard-and-cell. The two parts of what ATP pays in two cells."""

from _p3_14 import FULL, GIBBS, GREY, PAY, R, figure, math, page, tint, words

W, H = 0.85 * FULL, 2.2
CELLS = (("bacterium", 0.0004 * 0.010 / 0.003), ("resting muscle", 9e-6 * 0.004 / 0.008))


@figure("p3-14-standard-and-cell", size=(W, H), kind="graph",
        alt="Two bars. The bacterium: 31 kilojoules per mole of standard value and 17 from the strengths in the cell, 48 together. The resting muscle: 31 and 32, 63 together.")
def parts(c):
    page(c, W, H)

    def x(g):
        return 2.4 + g * 0.118

    for j, (cell, q) in enumerate(CELLS):
        y = 3.9 - 1.6 * j
        extra = -R * 310.15 * math.log(q) / 1000
        words(c, (2.25, y), cell, pos="left")
        for a, b, colour, k in ((0, 31, GREY, 0.7), (31, 31 + extra, PAY, 0.55)):
            c.path([(x(a), y - 0.42), (x(b), y - 0.42), (x(b), y + 0.42), (x(a), y + 0.42)], closed=True, color=colour, fill=tint(colour, k), width=0.9)
            c.text((x((a + b) / 2), y), f"${b - a:.0f}$")
        words(c, (x(31 + extra) + 0.1, y), f"${31 + extra:.0f}$ kJ/mol", pos="right", colour=GIBBS)
    words(c, (x(15.5), 4.85), "standard", colour=GREY)
    words(c, (x(31) + 0.1, 4.85), "strengths in the cell", pos="right", colour=PAY)
    c.arrow((x(0), 1.2), (x(66), 1.2), width=0.9)
    for g in range(0, 61, 20):
        c.segment((x(g), 1.12), (x(g), 1.28), width=0.8)
        c.text((x(g), 1.05), str(g), pos="below", size="footnotesize")
    c.text((x(66) + 0.05, 1.2), r"$-\Delta G'$", pos="right")
