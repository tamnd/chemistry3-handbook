"""Q2, Chapter 7, fig:cnf-error-share. The share of anti butane at 298.15 K, if the energy of 2.76 kJ/mol is wrong by 1, 2 or 4."""
from _q2_07 import EXACT, FULL, GREY, INK, dashes, figure, page, rect, shares, words


@figure("q2-07-error-into-share", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Three bars over a scale of the share from 0 to 100 percent, with an upright line at 60.4 percent. The bar for an error of 1 kJ/mol goes from 50 to 69 percent, the one for 2 from 40 to 77, and the one for 4 from 23 to 88.")
def errors(c):
    page(c, FULL, 2.15)
    x0, k = 2.75, 0.098
    of = lambda e: 100 * shares([(1, 0), (2, e)])[0]  # noqa: E731
    c.segment((x0, 1.1), (x0 + 100 * k, 1.1), color=INK, width=0.9)
    for v in range(0, 101, 20):
        c.segment((x0 + v * k, 1.1), (x0 + v * k, 1.0), color=INK, width=0.9)
        words(c, x0 + v * k, 0.75, str(v))
    words(c, x0 + 50 * k, 0.25, "share of anti at 298 K, percent")
    for i, e in enumerate((1, 2, 4)):
        lo, hi, y = of(2.76 - e), of(2.76 + e), 4.0 - 1.05 * i
        rect(c, x0 + lo * k, y - 0.26, x0 + hi * k, y + 0.26, color=EXACT, fill=EXACT, k=(0.6, 0.75, 0.88)[i])
        words(c, 0.1, y, f"± {e} kJ/mol", pos="right", gap=0)
        words(c, x0 + lo * k - 0.1, y, f"{lo:.0f}", pos="left", gap=0)
        words(c, x0 + hi * k + 0.1, y, f"{hi:.0f}", pos="right", gap=0)
    m = x0 + of(2.76) * k
    dashes(c, (m, 1.1), (m, 4.6))
    words(c, m, 4.9, "60 percent for 2.76 kJ/mol", color=GREY)
