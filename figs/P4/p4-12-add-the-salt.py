"""P4, Chapter 12, fig:cro-add-salt. Three settings of interactive/add-the-salt: k/k0 without salt and at I = 0.05 mol/L."""

from _p4_12 import FULL, GREY, MINUS, PLUS, bar, frame, page, salted

from chb.figlib import figure

ROWS = ((2, "two and one, equal signs", "+2", "2.36"), (0, "one partner is neutral", "0", "1"), (-2, "two and one, opposite signs", "-2", "0.42"))


@figure("p4-12-add-the-salt", size=(FULL, 2.6), kind="graph",
        alt="Three pairs of bars. For the product plus 2 the constant grows from 1 to 2.36 with salt. For the product zero it stays at 1. For the product minus "
            "2 it falls from 1 to 0.42.")
def add(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 9), (0, 2.6), (1.5, 1.95, 12.9, 6.0))
    f.axes("", "k/k_0", "", "", xticks=(), yticks=(0, 1, 2))
    for i, (z, words, name, value) in enumerate(ROWS):
        x, v = 1.5 + 3 * i, salted(z, 0.05)
        assert abs(v - float(value)) < 0.005
        bar(c, *f(x - 0.95, 0), *f(x - 0.1, 1), GREY, k=0.8)
        bar(c, *f(x + 0.1, 0), *f(x + 0.95, v), PLUS if z > 0 else MINUS if z else GREY)
        c.label(tuple(f(x - 0.52, 1)), "1", pos="above", gap=3)
        c.label(tuple(f(x + 0.52, v)), value, pos="above", gap=3)
        c.text((f(x - 0.52, 0)[0], 1.65), "no salt", size="footnotesize", color="muted")
        c.text((f(x + 0.52, 0)[0], 1.65), "salt", size="footnotesize", color="muted")
        c.label((f(x, 0)[0], 1.05), r"z_\mathrm{A}z_\mathrm{B} = " + name, pos="center")
        c.text((f(x, 0)[0], 0.45), words, size="footnotesize")
