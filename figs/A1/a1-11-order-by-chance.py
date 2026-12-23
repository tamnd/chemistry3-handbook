"""A1, Chapter 11, fig:cal-order. A drift of 0.002 for each reading, with the glasses in order and in a mixed order."""

from _a1_11 import C, STRUT, SOUP, W, best, dots, page, plot, rests

from chb.figlib import FULL, figure

STEP = 0.002
ROWS = (("read from thin to strong", (0, 2, 4, 6, 8, 10)), ("read in a mixed order", (6, 0, 10, 4, 2, 8)))


def read(order):
    return [0.050 * v + STEP * order.index(v) for v in C]


assert abs(best(C, read(ROWS[0][1]))[1] - 0.051) < 1e-9 and best(C, read(ROWS[0][1]))[2] < 1e-9
assert (round(best(C, read(ROWS[1][1]))[1], 4), round(best(C, read(ROWS[1][1]))[2], 4)) == (0.0501, 0.0041)


@figure("a1-11-order-by-chance", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Four plots. On the left the glasses were read from thin to strong. The points lie exactly on a line, and below nothing is left. On the right they were read in a mixed order. "
            "The line looks the same, and below six points jump up and down by up to 0.005. A digit beside each point says when it was read.")
def order(c):
    page(c, FULL, 3.2)
    for k, (head, o) in enumerate(ROWS):
        x0, y = 1.25 + k * W / 2, read(o)
        f = plot(c, (x0, 4.9, x0 + 5.0, 7.1), (0, 10.5), (0, 0.6), (0, 2, 4, 6, 8, 10), (0, 0.3, 0.6), "", "signal")
        c.text((x0 + 2.6, 7.75), STRUT + head)
        a, b, _, _, d = best(C, y)
        f.curve(lambda t, a=a, b=b: a + b * t, 0, 10.3, color="ink", width=1.2)
        dots(f, C, y)
        g = plot(c, (x0, 1.0, x0 + 5.0, 3.5), (0, 10.5), (-0.006, 0.006), (0, 2, 4, 6, 8, 10), (-0.005, 0, 0.005), "mg/L", "what is left", yl=("$-0.005$", "0", "0.005"))
        rests(g, C, d)
        for v, e in zip(C, d, strict=True):
            c.text(tuple(g(v, e) + ((0.12, 0.3) if e > -1e-6 else (0.12, -0.3) if e > -0.004 else (0.3, 0.12))), STRUT + str(o.index(v) + 1), color=SOUP, size="small")
        c.text((x0 + 5.1, 4.0), STRUT + "red: 1st, 2nd, 3rd reading", pos="left", color=SOUP, size="small")
