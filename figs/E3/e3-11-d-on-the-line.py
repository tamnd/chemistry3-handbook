"""E3, Chapter 11, fig:hur-d-on-line. How to read D from a line."""

from _e3_11 import COMPUTED, CURD, FULL, HEAT, INK, figure, graph, page, tens, words


@figure("e3-11-d-on-the-line", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A straight line of living cells against time at 60 degrees Celsius, from one million down to ten in 22.5 minutes. Two "
            "steps are drawn at the line: down by one power of ten, and to the right by 4.5 minutes, which is D.")
def d_on_line(c):
    page(c, FULL, 2.7)
    d = CURD["Salmonella"][60]
    ticks, names = tens(1, 6)
    f = graph(c, (0, 25), (1, 6), (1.5, 1.3, 9.6, 5.8), [0, 5, 10, 15, 20, 25], ticks, "time in minutes", "living cells in a gram", yl=[r"10", *names[1:]])
    f.trace([0, 5 * d], [6, 1], COMPUTED, 2.0)
    for k in (1, 3):
        a, b = f.P((k * d, 6 - k)), f.P((k * d, 5 - k))
        e = f.P(((k + 1) * d, 5 - k))
        c.arrow(a, b, color=INK, width=1.5)
        c.arrow(b, e, color=HEAT, width=1.5)
    x, y = f.P((1.5 * d, 4))
    words(c, x, y - 0.27, "$D$", color=HEAT)
    x, y = f.P((3.5 * d, 2))
    words(c, x, y - 0.27, "$D$", color=HEAT)
    words(c, 10.0, 4.7, "down: a tenth is left", pos="right")
    words(c, 10.0, 4.1, "to the right: the time $D$", pos="right", color=HEAT)
    words(c, 10.0, 3.3, "on this line 4.5 min", pos="right", color="mutedtext")
