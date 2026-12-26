"""P6, Chapter 7, fig:keq-terms. The terms of the three sums of turning at room temperature."""

from _p6_07 import ENERGY, FULL, GREY, MANY, ROOM, SMALL, WAY, page, rect, rot, term, words

from chb.figlib import figure


@figure("p6-07-hd-term-by-term", size=(FULL, 3.0), kind="graph",
        alt="Three groups of bars for the levels J = 0 to 5 at 298 kelvin. HD: 1.00, 1.95, 1.37, 0.53, 0.12, 0.02, sum 4.988. H2 with weights one "
            "quarter and three quarters: 0.25, 1.27, 0.22, 0.17, 0.01, sum 1.922. D2 with weights six ninths and three ninths: 0.67, "
            "0.75, 1.40, 0.41, 0.33, 0.05, sum 3.636.")
def f(c):
    page(c, FULL, 3.0)
    y0, k, w = 1.35, 2.25, 0.5
    for i, (n, name, color) in enumerate((("HD", "HD", ENERGY), ("H2", "H$_2$", WAY), ("D2", "D$_2$", MANY))):
        x0 = 0.6 + 4.35 * i
        c.segment((x0 - 0.1, y0), (x0 + 6 * 0.62, y0), width=0.9)
        for j in range(6):
            v = term(n, j, ROOM)
            x = x0 + 0.62 * j
            odd = j % 2 and n != "HD"
            rect(c, x, y0, x + w, y0 + k * v, color=color, fill=color, k=0.45 if odd else 0.8, width=0.8)
            words(c, x + w / 2, y0 + k * v + 0.2, f"{v:.2f}", size=SMALL)
            words(c, x + w / 2, y0 - 0.25, str(j), size=SMALL, color=GREY)
        words(c, x0 + 1.8, 6.95, name, color=color)
        words(c, x0 + 1.8, 6.45, ("no weights", "even $J$: 1/4, odd $J$: 3/4", "even $J$: 6/9, odd $J$: 3/9")[i], size=SMALL, color=GREY)
        words(c, x0 + 1.8, 0.35, f"sum {rot(n, ROOM):.3f}", color=color)
    words(c, 0.42, y0 - 0.25, "$J$", size=SMALL, color=GREY)
