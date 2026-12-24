"""P6, Chapter 3, fig:prt-three-views. The sample with two states as a warm thing, as a crowd and as a graph."""

from _p6_03 import (BACK, ENERGY, FACTOR, FULL, GREY, STORE, arrow, graph, levels, mole, page, rect, rounded, words)

from chb.figlib import figure


@figure("p6-03-three-views-two-states", size=(FULL, 2.8), kind="drawing",
        alt="On the left a crystal on a warm plate with a thermometer that shows 50 K. In the middle a hundred "
            "molecules on two levels, 92 below and 8 above. On the right the heat capacity against the "
            "temperature: a hump with its top at 50 K, small at 20 K and nearly zero at 300 K.")
def f(c):
    page(c, FULL, 2.8)
    rect(c, 0.5, 1.2, 3.3, 1.65, fill=ENERGY, k=0.75, width=0.9)                      # the warm plate
    c.path([(0.8, 1.65), (3.0, 1.65), (2.75, 3.2), (1.05, 3.2)], closed=True, width=1.0, fill="#DBE4F8", layer=BACK)
    rect(c, 1.75, 2.1, 2.05, 5.9, fill="white", width=0.9, k=1)
    rect(c, 1.84, 2.2, 1.96, 3.9, color=None, fill=ENERGY, k=0.1)
    c.circle((1.9, 2.15), 0.24, color=ENERGY, width=0.9, fill=ENERGY)
    words(c, 2.2, 5.0, "50 K", pos="right")
    words(c, 1.9, 0.5, "one number")
    up = rounded([100 * mole(50)[1], 100 * (1 - mole(50)[1])], 100)
    assert up == [8, 92]
    levels(c, 4.7, 7.7, 1.45, 3.1, (0, 1), (92, 8), r=0.075, across=17)
    arrow(c, (4.35, 1.3), (4.35, 5.5))
    words(c, 4.35, 5.85, "energy", color=ENERGY)
    words(c, 6.2, 0.5, "a hundred molecules")
    f = graph(c, (9.1, 1.45, 12.9, 5.4), (0, 320), (0, 4.2), (20, 50, 300), (), "", "", grid=False)
    f.curve(lambda t: mole(t)[3] if t > 2 else 0, 0, 320, color=FACTOR, width=1.5)
    for t in (20, 50, 300):
        c.segment(f(t, 0), f(t, mole(t)[3]), color=GREY, width=0.8, dash="dashed")
    assert mole(20)[3] < 0.21 * mole(50)[3] and mole(300)[3] < 0.1 * mole(50)[3]
    words(c, 8.8, 5.85, "heat for one more kelvin", pos="right")
    words(c, 11.0, 0.5, "temperature / K", color=STORE)
