"""P3, Chapter 14, fig:cou-constants-multiply. Three pairs at 1000 K, with the constants as lengths."""

from _p3_14 import (
    FULL,
    PAY,
    STRUT,
    SUM,
    UP,
    figure,
    gibbs,
    log_k,
    name,
    page,
    pl,
    tint,
    words,
)

H = 3.3
PAIRS = ("Cu2O", "SnO2", "ZnO")


@figure("p3-14-constants-multiply", size=(FULL, H), kind="graph",
        alt="Three groups of three bars on a scale of the logarithm of the constant, from minus 30 to plus 30. Copper oxide: splitting minus 10.0, carbon plus 20.9, "
            "sum plus 10.9. Tin oxide: minus 19.2, plus 20.9, sum plus 1.7. Zinc oxide: minus 25.9, plus 20.9, sum minus 5.0.")
def multiply(c):
    page(c, FULL, H)
    f = pl.Frame(c, (-30, 30), (0, 1), box=(2.7, 0.95, 11.7, 7.6))
    f.axes(r"\log K", "", "", "", xticks=(-30, -20, -10, 0, 10, 20, 30), yticks=(), over=(0.3, 0.1), grid=False, yat=0)
    carbon = log_k(gibbs("CO", 1000), 1000)
    for j, oxide in enumerate(PAIRS):
        top = 7.25 - 2.15 * j
        split = -log_k(gibbs(oxide, 1000), 1000)
        total = split + carbon
        words(c, (0.1, top - 0.5), name(oxide), pos="right")
        words(c, (0.1, top - 0.95), "with carbon", pos="right", size="footnotesize")
        for k, (a, b, colour, text) in enumerate(((0, split, UP, "splits"), (split, total, PAY, "carbon"), (0, total, SUM, "sum"))):
            y = top - 0.5 * k
            p, q = f(a, 0)[0], f(b, 0)[0]
            c.path([(p, y - 0.17), (q, y - 0.17), (q, y + 0.17), (p, y + 0.17)], closed=True, color=colour, fill=tint(colour, 0.5), width=0.9)
            value = b - a
            right = k == 1 or b > 0
            c.text((max(p, q, f(0, 0)[0]) + 0.06 if right else min(p, q) - 0.06, y), STRUT + f"{text} ${value:+.1f}$", pos="right" if right else "left", color=colour, size="footnotesize")
        if j < 2:
            c.segment((0.1, top - 1.58), (12.2, top - 1.58), color="light", width=0.6)
