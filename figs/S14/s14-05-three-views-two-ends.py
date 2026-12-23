"""S14, Chapter 5, fig:une-three-views-two-ends. The stream, some of its molecules, and one molecule with its two ends."""

import math

from _s14_05 import MINUS, PLUS, ball, delta, stick, stream
from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import chem as ch


@figure("s14-05-three-views-two-ends", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of water. What you see: a thin stream that falls from a cup. What the particles do: many bent molecules of one red ball "
            "and two white balls, close together and turned in all directions. What the symbols say: O with delta minus, in a blue "
            "field, and two H with delta plus, in red fields.")
def ends(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.polygon([(2.9, 7.2), (7.1, 7.2), (7.4, 8.9), (2.6, 8.9)], fill=tint("#7DB7DE", 0.35), color=None)
    see.path([(4.8, 7.2), (2.9, 7.2), (2.4, 9.9)], width=1.4)
    see.path([(5.2, 7.2), (7.1, 7.2), (7.6, 9.9)], width=1.4)
    stream(see, 5, 7.2, 0.4, w=0.26)
    for k, (x, y) in enumerate((1.6 + 2.25 * i + (0.55 if j % 2 else 0), 1.6 + 2.2 * j) for j in range(4) for i in range(4) if i < 3 or j % 2 == 0):
        ch.molecule(do, (x + 0.12 * (k * 5 % 3 - 1), y + 0.1 * (k * 7 % 3 - 1)), "H2O", r=0.58, turn=(k * 137) % 360, show="none")
    o = (5, 6.2)
    hs = [(5 + s * 3.0 * math.sin(math.radians(52.25)), 6.2 - 3.0 * math.cos(math.radians(52.25))) for s in (-1, 1)]
    symbols.circle((5, 6.7), 1.75, fill=tint(MINUS, 0.82), color=None, layer=FILL)
    for h in hs:
        symbols.circle((5 + 1.12 * (h[0] - 5), 6.2 + 1.12 * (h[1] - 6.2)), 1.35, fill=tint(PLUS, 0.85), color=None, layer=FILL)
        stick(symbols, o, h)
        ball(symbols, h, "H", 0.8)
    ball(symbols, o, "O", 1.05)
    delta(symbols, (5, 8.95), "-")
    for s, h in zip((-1, 1), hs, strict=True):
        delta(symbols, (h[0] + s * 0.4, h[1] - 1.75), "+")
