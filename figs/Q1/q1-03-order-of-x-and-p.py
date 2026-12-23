"""Q1, Chapter 3, fig:ope-order-of-x-and-p. "Times x" and "take the slope" on the function x^2, in both orders, and the difference."""

from _q1_03 import GREY, INK, KINETIC, PLUS, W95, frame, page, text

from chb.figlib import figure

H = 2.7


@figure("q1-03-order-of-x-and-p", size=(W95, H), kind="graph",
        alt="Two rows of three small graphs. Upper row: x squared, times x gives x cubed, the slope of it is three x squared. Lower row: x squared, its slope is two x, times x gives two x squared. On the right a larger graph "
            "holds both ends and their difference, which is x squared again.")
def order(c):
    page(c, W95, H)
    rows = (((lambda x: x * x, "$x^2$"), (lambda x: x ** 3, "$x^3$"), (lambda x: 3 * x * x, "$3x^2$")),
            ((lambda x: x * x, "$x^2$"), (lambda x: 2 * x, "$2x$"), (lambda x: 2 * x * x, "$2x^2$")))
    for r, (row, y, ways) in enumerate(zip(rows, (4.35, 0.95), ((r"times $x$", "slope"), ("slope", r"times $x$")))):
        for i, (g, name) in enumerate(row):
            x0 = 0.2 + 2.95 * i
            f = frame(c, (0, 1), (0, 3), (x0, y, x0 + 1.55, y + 1.75))
            f.axes("", "", "", "", xticks=(), yticks=(), over=0.05)
            col = PLUS if i == 0 else INK if i == 1 else (KINETIC, GREY)[r]
            f.curve(g, 0, 1, color=col, width=1.7)
            text(c, x0 + 0.72, y + 2.05, name, col)
            if i < 2:
                c.arrow((x0 + 1.75, y + 0.7), (x0 + 2.8, y + 0.7), color=INK, width=1.1)
                text(c, x0 + 2.28, y + 1.0, ways[i], INK)
    f = frame(c, (0, 1), (0, 3), (8.95, 1.55, 11.6, 5.55))
    f.axes("x", "", "", "", xticks=(0, 1), yticks=(0, 1, 2, 3), over=0.08)
    for k, col, dash, words in ((3, KINETIC, "solid", "$3x^2$"), (2, GREY, "dashed", "$2x^2$"), (1, PLUS, "solid", "$x^2$")):
        f.curve(lambda x: k * x * x, 0, 1, color=col, width=2.4 if k == 1 else 1.6, dash=dash)
        text(c, 11.75, f(1, k)[1], words, col, "right", gap=0)
    text(c, 10.3, 6.35, "both ends", INK)
    text(c, 10.3, 0.4, "difference: $x^2$", PLUS)
