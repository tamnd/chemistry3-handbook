"""E3, Chapter 12, fig:mbc-brown. Browning against time at 30 and at 15 degrees Celsius, a model."""

from _e3_12 import (
    FULL,
    WATER,
    dashed,
    dot,
    figure,
    graph,
    page,
    words,
)


@figure("e3-12-brown-in-the-cold", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Two straight lines from zero. At 30 degrees Celsius the colour is reached after 6 months. At 15 degrees Celsius the "
            "same colour is reached after 17 months. A dashed line marks the colour of the ready sauce.")
def brown_in_the_cold(c):
    page(c, FULL, 2.45)
    f = graph(c, (0, 24), (0, 1.5), (1.2, 1.35, 10.2, 5.3), [0, 6, 12, 18, 24], [0, 0.5, 1, 1.5], "months", "colour", yl=["0", "", "", ""])
    for v, name in ((0.5, "half"), (1, "ready")):
        words(c, 1.05, f.P((0, v))[1], name, "left")
    late = 6 * 2 ** 1.5
    assert round(late) == 17
    f.trace([0, 9], [0, 1.5], "#B91C1C", 2.2)
    f.trace([0, 24], [0, 24 / late], WATER, 2.2)
    dashed(c, f.P((0, 1)), f.P((24, 1)))
    for m, color in ((6, "#B91C1C"), (late, WATER)):
        dashed(c, f.P((m, 0)), f.P((m, 1)), color)
        dot(c, f.P((m, 1)), "open", color, 0.12)
    words(c, f.P((9.4, 0))[0], 5.0, "30 °C: 6 months", "right", "#B91C1C")
    words(c, 10.35, f.P((0, 1.36))[1], "15 °C: 17 months", "right", WATER)
    for k, (y, s) in enumerate(((3.0, "one step of 10 °C"), (2.55, "makes it twice as"), (2.1, "slow: a model"))):
        words(c, 10.35, y, s, "right", "mutedtext")
