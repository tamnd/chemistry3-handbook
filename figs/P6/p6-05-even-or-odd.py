"""P6, Chapter 5, fig:stp-even-or-odd. The terms at T = 30 theta, the even and the odd levels with different bars."""

from _p6_05 import ENERGY, FULL, WAY, graph, hatch, page, rect, terms, words

from chb.figlib import figure

T = 30


@figure("p6-05-even-or-odd", size=(FULL, 2.8), kind="graph",
        alt="Bars for J from 0 to 18, highest at J = 3 and 4 with about 4.7. Even and odd bars take turns and form one hill. The "
            "even ones add up to 15.17 and the odd ones to 15.17.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.5, 1.3, 12.9, 6.4), (-0.7, 18.7), (0, 5.4), [0, 3, 6, 9, 12, 15, 18], [0, 2, 4], "$J$", "term of the level")
    w = terms(T, 60)
    for j, v in enumerate(w[:19]):
        a, b = g(j - 0.4, 0), g(j + 0.4, v)
        if j % 2:
            rect(c, *a, *b, color=ENERGY, width=0.8)
            if v > 0.05:
                hatch(c, *a, *b, color=ENERGY, step=0.14)
        else:
            rect(c, *a, *b, color=WAY, fill=WAY, k=0.5)
    even, odd = sum(w[::2]), sum(w[1::2])
    assert f"{even:.2f}" == f"{odd:.2f}" == "15.17"
    x, y = 8.6, 5.7
    rect(c, x, y - 0.17, x + 0.5, y + 0.17, color=WAY, fill=WAY, k=0.5)
    words(c, x + 0.7, y, f"even $J$: together {even:.2f}", pos="right", color=WAY)
    y -= 0.7
    rect(c, x, y - 0.17, x + 0.5, y + 0.17, color=ENERGY, width=0.8)
    hatch(c, x, y - 0.17, x + 0.5, y + 0.17, color=ENERGY, step=0.14)
    words(c, x + 0.7, y, f"odd $J$: together {odd:.2f}", pos="right", color=ENERGY)
