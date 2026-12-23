"""P3, Chapter 3, fig:tab-zeros. The reaction to ammonia with two tables, and with a mixture of both."""

from _p3_03 import GREY, HEAT, STOCK, STRUT, WORK, page, rect, tint, words

from chb.figlib import FULL, figure

N, H, F = 472.68, 217.998, -45.94                        # atoms of nitrogen and hydrogen from the elements, and ammonia; cox1989
ATOMS = {"N2": -2 * N, "H2": -2 * H, "NH3": F - N - 3 * H}


@figure("p3-03-two-tables-two-zeros", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table for nitrogen and three of hydrogen to two of ammonia. From the elements: 0, 0 and minus 91.88, difference minus 91.88. From free atoms: minus "
            "945.36, minus 1307.99 and minus 2345.23, difference minus 91.88. Mixed: plus 2161.47, crossed out.")
def zeros(c):
    page(c, FULL, 2.6)
    a = (0.0, 0.0, 2 * F)
    b = (ATOMS["N2"], 3 * ATOMS["H2"], 2 * ATOMS["NH3"])
    d1, d2, bad = a[2] - a[0] - a[1], b[2] - b[0] - b[1], a[2] - b[0] - b[1]
    assert abs(d1 - d2) < 1e-6 and round(bad, 2) == 2161.47
    x = (3.0, 5.0, 7.3, 9.6, 12.1)
    heads = ("counted from", r"$\mathrm{N_2(g)}$", r"$3\,\mathrm{H_2(g)}$", r"$2\,\mathrm{NH_3(g)}$", r"$\Delta H^\circ$")
    for k, (q, t) in enumerate(zip(x, heads)):
        words(c, q, 6.05, t, STOCK, pos="left" if k == 0 else "center")
    c.segment((0.1, 5.65), (13.36, 5.65), color="ink", width=1.0)
    say = lambda v: "$0$" if v == 0 else f"${v:+.2f}$" if v > 0 else f"${v:.2f}$"
    for y, name, row, d, col in ((4.95, "the elements", a, d1, WORK), (3.75, "free atoms", b, d2, STOCK)):
        rect(c, 0.1, y - 0.5, 13.36, y + 0.5, tint(col, 0.92), None)
        words(c, x[0], y, name, col, pos="left")
        for q, v in zip(x[1:], (*row, d)):
            words(c, q, y, say(v), col)
    y = 2.35
    words(c, x[0], y, "a mixture", HEAT, pos="left")
    for q, v, col in zip(x[1:], (b[0], b[1], a[2]), (STOCK, STOCK, WORK)):
        words(c, q, y, say(v), col)
    c.text((x[4], y), STRUT + say(bad), color=HEAT, gap=0)
    c.segment((x[4] - 0.95, y - 0.22), (x[4] + 0.95, y + 0.24), color=HEAT, width=1.6)
    c.segment((0.1, 1.7), (13.36, 1.7), color="ink", width=0.8)
    words(c, 6.73, 1.15, r"$\Delta H^\circ$ is the third number minus the first two, all in kJ/mol", GREY)
    words(c, 6.73, 0.5, "the wrong sum took each side of the arrow from another table", HEAT)
