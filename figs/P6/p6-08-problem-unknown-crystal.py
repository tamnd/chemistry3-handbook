"""P6, Chapter 8, fig:qui-unknown. The heat of an invented crystal with two atoms in its formula."""

from _p6_08 import FULL, R, SMALL, einstein, graph, invented, log10, page, words

from chb.figlib import figure

LOW, HIGH = 60, 600


@figure("p6-08-problem-unknown-crystal", size=(FULL, 2.9), kind="graph",
        alt="Temperature from 5 to 2000 kelvin by powers of ten, heat from 0 to 55. Open rings rise from 0 to 12.5 at 20 kelvin, make a "
        "landing near 25 between 60 and 90, and rise again over 37 at 200 to nearly 50.")
def f(c):
    page(c, FULL, 2.9)
    ticks = [5, 10, 20, 50, 100, 200, 500, 1000, 2000]
    g = graph(
        c,
        (1.3, 1.35, 12.9, 6.4),
        (log10(5), log10(2000)),
        (0, 55),
        [log10(t) for t in ticks],
        range(0, 51, 10),
        "$T$ / K",
        "heat in J/(K mol)",
        xticklabels=[str(t) for t in ticks],
    )

    def heat(t):
        return einstein(LOW, t) + einstein(HIGH, t)

    assert abs(heat(20) - 12.5) < 0.5 and abs(heat(200) - 37.4) < 0.7 and abs(heat(75) - 3 * R) < 0.8 and 23 < heat(60) < 26 > heat(90)
    points = [
        5,
        7,
        9,
        11,
        13,
        15,
        17.5,
        20,
        23,
        27,
        32,
        38,
        45,
        52,
        60,
        70,
        80,
        90,
        105,
        120,
        135,
        155,
        175,
        200,
        230,
        265,
        310,
        360,
        430,
        520,
        650,
        850,
        1100,
        1450,
        1950,
    ]
    invented(c, [g(log10(t), heat(t)) for t in points])
    words(c, *g(log10(6), 45), "invented", pos="right", size=SMALL)
