"""S14, Chapter 2, fig:giv-pair-in-the-hot-gas. One pair in the gas and a row from the crystal, to one scale."""

from _s14_02 import EDGE, MARK, STRUT, ion, page

from chb.figlib import FULL, figure

PAIR = 236.0             # pm, NIST Chemistry WebBook: 2.3608 angstrom


@figure("s14-02-pair-in-the-hot-gas", size=(FULL, 1.35), kind="particles",
        alt="Left: one plus and one minus with 236 pm between them. Right: a row of four ions with 282 pm between each two neighbours.")
def pair_in_the_hot_gas(c):
    page(c, FULL, 1.35)
    s, y = 0.0088, 2.4
    for x0, d, n, words in ((0.95, PAIR, 2, "a pair in the hot gas"), (5.2, EDGE, 4, "a row in the crystal")):
        for k in range(n):
            x = x0 + s * d * k
            ion(c, x, y, k % 2 == 0, 0.36 if k % 2 == 0 else 0.5)
            c.segment((x, y - 0.62), (x, y - 1.0), color=MARK, width=0.7)
        for k in range(n - 1):
            a, b = x0 + s * d * k, x0 + s * d * (k + 1)
            for p, q in ((a, b), (b, a)):
                c.arrow((p, y - 0.85), (q, y - 0.85), color=MARK, width=1.0)
            c.text(((a + b) / 2, y - 1.18), STRUT + f"{d:.0f} pm", color=MARK, size="footnotesize")
        c.text((x0 + s * d * (n - 1) / 2, 0.32), STRUT + words)
