"""P6, Chapter 4, fig:mon-levels-one. Eight levels of one direction and their Boltzmann factors."""

from _p6_04 import FACTOR, FULL, GREY, SMALL, WAY, exp, page, rect, words

from chb.figlib import figure


@figure("p6-04-levels-one-direction", size=(FULL, 3.2), kind="drawing",
        alt="Eight levels at the heights 1, 4, 9, 16, 25, 36, 49 and 64 of a lowest step, so the distances grow. "
            "Beside each level a bar for its Boltzmann factor. With a lowest step of a twentieth of kT the factors "
            "are 0.95, 0.82, 0.64, 0.45, 0.29, 0.17, 0.09 and 0.04.")
def f(c):
    page(c, FULL, 3.2)
    a, y0, step = 0.05, 0.7, 0.097
    words(c, 1.6, 7.75, "number $j$", color=WAY)
    words(c, 5.0, 7.75, "energy in lowest steps")
    words(c, 10.0, 7.75, r"factor $\mathrm{e}^{-\varepsilon/(kT)}$", color=FACTOR)
    got = []
    for j in range(1, 9):
        y = y0 + step * j * j
        v = exp(-a * j * j)
        got.append(round(v, 2))
        c.segment((2.2, y), (6.2, y), width=1.1)
        words(c, 1.6, y, str(j), color=WAY, size=SMALL)
        words(c, 6.4, y, str(j * j), size=SMALL, pos="right")
        rect(c, 7.8, y - 0.11, 7.8 + 4.2 * v, y + 0.11, color=FACTOR, fill=FACTOR, k=0.6, width=0.7)
        words(c, 7.95 + 4.2 * v, y, f"{v:.2f}", pos="right", size=SMALL, color=FACTOR)
    assert got == [0.95, 0.82, 0.64, 0.45, 0.29, 0.17, 0.09, 0.04]
    c.segment((7.8, 0.5), (7.8, 7.2), width=0.8)
    c.segment((2.2, y0), (2.2, 7.2), color=GREY, width=0.8)
    c.segment((6.2, y0), (6.2, 7.2), color=GREY, width=0.8)
    words(c, 4.2, 0.28, "drawn for a lowest step of $kT/20$", size=SMALL, color=GREY)
