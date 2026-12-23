"""P4, Chapter 1, fig:rat-signal-to-amount. One run in three layers: the pressure, the amounts, the extent."""

import math

from _p4_01 import FORMED, FULL, K26, USED, card, frame, page, tint

from chb.figlib import figure
from chb.figlib import BACK as LOW

X = lambda t: 1 - math.exp(-K26 * t)                   # noqa: E731  the part of the N2O5 that has reacted


@figure("p4-01-signal-to-amount", size=(FULL, 3.4), kind="graph",
        alt="Three graphs under each other with the same time axis. On top the signal, a pressure that rises. In the middle the "
            "amounts: N2O5 falls, NO2 rises twice as fast, O2 rises half as fast. Below the extent, one rising curve. Beside the "
            "way down stand the questions: what does the instrument count, and which equation?")
def layers(c):
    page(c, FULL, 3.4)
    boxes = ((6.15, 7.75), (3.55, 5.15), (0.75, 2.55))
    names = (("the signal", "what you read"), ("the amounts", "what the equation", "speaks about"),
             ("the extent", "what the rate counts"))
    for (y0, y1), words in zip(boxes, names, strict=True):
        for i, w in enumerate(words):
            c.text((0.05, y1 - 0.35 - 0.45 * i), w, pos="right", gap=0, color="ink" if i == 0 else "muted")
    tops = (("S", 1.6, [(lambda t: 0.4 + X(t), "ink", "solid", "", 0)]),
            ("n", 2.2, [(lambda t: 1 - X(t), USED, "solid", "N_2O_5", 3), (lambda t: 2 * X(t), FORMED, "solid", "NO_2", 17),
                        (lambda t: X(t) / 2, FORMED, "dashed", "O_2", 21)]),
            ("\\xi", 1.2, [(lambda t: X(t), "ink", "solid", "", 0)]))
    for i, ((y0, y1), (name, top, curves)) in enumerate(zip(boxes, tops, strict=True)):
        f = frame(c, (0, 25), (0, top), (3.9, y0, 9.4, y1))
        f.axes("t", name, xticks=(), yticks=(), over=0.22, grid=False)
        for fn, colour, dash, word, at in curves:
            f.curve(fn, 0, 25, color=colour, dash=dash)
            if word:
                c.label(f(at, fn(at)), rf"\mathrm{{{word}}}", pos="below" if word in ("NO_2",) else "above", color=colour, gap=4)
        c.path([f(8, 0), f(8, top)], color="muted", width=0.5, dash="dashed", layer=LOW)
    for y, words in ((5.65, ("What does the", "instrument count?")), (3.05, ("Which equation?",))):
        card(c, 10.35, y - 0.55, 13.4, y + 0.55, "muted", tint("ink", 0.94))
        for i, w in enumerate(words):
            c.text((11.87, y + 0.21 * (len(words) - 1) - 0.42 * i), w, pos="center")
        c.arrow((10.05, y + 1.05), (10.05, y - 1.05), width=1.4)
