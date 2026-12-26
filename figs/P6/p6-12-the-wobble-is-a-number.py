"""P6, Chapter 12, fig:ups-number. The energy of a hundred molecules with two states against the time."""

from _p6_12 import BACK, ENERGY, FACTOR, FULL, SMALL, chance, graph, mean, page, rect, sqrt, start, upper, variance, words

from chb.figlib import figure


@figure("p6-12-the-wobble-is-a-number", size=(FULL, 2.7), kind="graph",
        alt="The number of packets of 100 molecules against the time: a restless line between 14 and 41 around the mean of 27. A band "
        "from 22.5 to 31.3 marks one spread to each side.")
def f(c):
    page(c, FULL, 2.7)
    p, s = upper(1), sqrt(100 * upper(1) * (1 - upper(1)))
    assert f"{100 * p:.0f} {s:.1f} {s * s:.1f}" == "27 4.4 19.7"
    start(3)
    state = [chance() < p for _ in range(100)]
    seen = []
    for step in range(60000):
        i = chance(100)
        state[i] = chance() < p
        if step % 100 == 99:
            seen.append(sum(state))
    assert abs(mean(seen) - 26.9) < 0.6 and abs(sqrt(variance(seen)) - 4.43) < 0.25
    g = graph(c, (1.3, 1.2, 10.6, 5.8), (0, 600), (0, 45), [], (0, 10, 20, 30, 40), "time", "energy in packets")
    (x0, y0), (x1, y1) = g(0, 100 * p - s), g(600, 100 * p + s)
    rect(c, x0, y0, x1, y1, color=None, fill=FACTOR, k=0.8, layer=BACK)
    c.path([g(i, n) for i, n in enumerate(seen)], color=ENERGY, width=0.8)
    c.segment(g(0, 100 * p), g(600, 100 * p), color=FACTOR, width=1.8)
    words(c, x1 + 0.2, g(0, 27)[1], "mean 27", pos="right", color=FACTOR)
    words(c, x1 + 0.2, y1 + 0.1, "+ 4.4", pos="right", size=SMALL, color=FACTOR)
    words(c, x1 + 0.2, y0 - 0.1, "$-$ 4.4", pos="right", size=SMALL, color=FACTOR)
    words(c, x1 + 0.2, 1.55, "$C_V = 19.7\\,k$", pos="right")
