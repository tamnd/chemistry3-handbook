"""P3, Chapter 6, fig:gib-check-which-relation. Three questions about entropy and four instruments."""

from _p3_06 import ENTROPY, GREY, HEAT, STOCK, WORK, box, page, say, thermometer, tint

from chb.figlib import WIDE, figure

H = 3.0


@figure("p3-06-check-which-relation", size=(WIDE, H), kind="drawing",
        alt="Left three boxes: A, a solid is pressed; B, a gas gets more room; C, stretched rubber is pulled harder. Each asks for the entropy. Right four instruments: a ruler, a thermometer, a pressure gauge and a voltmeter.")
def which(c):
    page(c, WIDE, H)
    say(c, 2.6, 7.2, "What does the entropy do?", ENTROPY)
    for k, (n, rows) in enumerate((("A", ["a solid", "is pressed"]), ("B", ["a gas gets", "more room"]), ("C", ["stretched rubber", "is pulled harder"]))):
        y = 5.8 - 2.15 * k
        say(c, 0.35, y, n, ENTROPY, size="large")
        box(c, 2.75, y, 3.9, 1.5, rows, ENTROPY)
    x = 6.6
    c.polygon([(x - 0.6, 6.0), (x + 0.6, 6.0), (x + 0.6, 6.45), (x - 0.6, 6.45)], fill=tint("#CA8A04", 0.6), color=STOCK, width=0.9)
    for i in range(9):
        c.segment((x - 0.5 + 0.125 * i, 6.45), (x - 0.5 + 0.125 * i, 6.25 if i % 2 else 6.18), color=STOCK, width=0.6)
    thermometer(c, x, 4.2, 1.05, 0.6)
    for y, letter, col in ((2.9, "p", WORK), (1.1, "V", GREY)):
        c.circle((x, y), 0.6, color=STOCK, fill="white", width=1.3)
        c.arrow((x, y - 0.15), (x + 0.32, y + 0.33), color=HEAT, width=1.2)
        c.polygon([(x - 0.12, y - 0.6), (x + 0.12, y - 0.6), (x + 0.12, y - 0.8), (x - 0.12, y - 0.8)], fill=STOCK, color=None)
        say(c, x - 0.15, y - 0.3, f"${letter}$", col, size="footnotesize")
    for y, t in ((6.22, "ruler"), (4.7, "thermometer"), (2.9, "pressure gauge"), (1.1, "voltmeter")):
        say(c, 7.6, y, t, pos="right", gap=0)
