"""O3, Chapter 6: data lab fit."""

from _o3_06 import CENTRE, IN, NITRO, OUT, PLAIN, Eyring, axes, measured, np, page, words

from chb.figlib import FULL, figure


@figure("o3-06-data-lab-fit", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two graphs against 1/T for four temperatures. Left: the logarithm of k over T for the nitro ester above and the plain ester below, two "
            "falling lines that look parallel. Right: the logarithm of the ratio, enlarged. The four points rise from 4.28 to 4.78 on "
            "a line.")
def data_lab_fit(c):
    page(c, FULL, 2.5)
    a, b = Eyring(PLAIN), Eyring(NITRO)
    left = axes(c, (1.5, 6.3, 1.2, 5.3), (3.15, 3.7), (-14.5, -5), [3.2, 3.4, 3.6], [-14, -10, -6], "$1/T$, in $10^{-3}$ K$^{-1}$", "$\\ln(k/T)$")
    right = axes(c, (8.4, 13.2, 1.2, 5.3), (3.15, 3.7), (4.2, 4.85), [3.2, 3.4, 3.6], [4.2, 4.4, 4.6, 4.8], "$1/T$, in $10^{-3}$ K$^{-1}$", "$\\ln q$",
                 ywords=["4.2", "4.4", "4.6", "4.8"])
    for e, colour, name, up in ((a, IN, "plain ester", 0.55), (b, OUT, "with the nitro group", 0.55)):
        c.segment(left(3.17, e.line(3.17e-3)), left(3.68, e.line(3.68e-3)), color=colour, width=1.0)
        for x, y in zip(e.x, e.y):
            measured(c, *left(1e3 * x, y))
        p = left(3.42, e.line(3.42e-3))
        words(c, p[0] - 0.35, p[1] + up, name, colour, "right")
    q = b.y - a.y
    m, n = np.polyfit(a.x, q, 1)
    assert round(m) == 1066 and round(n, 3) == 0.866
    c.segment(right(3.17, n + m * 3.17e-3), right(3.68, n + m * 3.68e-3), color=CENTRE, width=1.2)
    for x, y in zip(a.x, q):
        measured(c, *right(1e3 * x, y))
    words(c, 8.75, 4.75, "slope 1066 K", CENTRE, "right")
