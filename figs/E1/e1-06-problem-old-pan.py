"""E1, Chapter 6, fig:pan-problem-year. The mass of an iron pan over a year. The readings are invented."""

from _e1 import page
from _e1_06 import CHAIN, RUST

from chb.figlib import BACK, figure
from chb.figlib import physics as ph

WIDE = 4.5                                       # inches, 0.85 of the text
WEEKS = tuple(range(0, 53, 4))
MASS = (2512, 2513, 2514, 2514, 2515, 2515, 2516, 2513, 2514, 2514, 2515, 2515, 2516, 2516)
assert len(WEEKS) == len(MASS)


@figure("e1-06-problem-old-pan", size=(WIDE, 2.4), kind="graph",
        alt="A graph of the mass of a pan against the week. It begins at 2,512 grams, climbs by single grams to 2,516 grams in week 24, falls to 2,513 in week 28, and climbs to 2,516 again until week 52.")
def year(c):
    page(c, WIDE, 2.4)
    f = ph.Frame(c, (0, 52), (2511, 2517), box=(1.5, 1.2, 10.6, 5.2))
    f.axes("", "", "", "", xticks=[0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52], yticks=[])
    for g in range(2511, 2518):
        c.segment(f(0, g), f(52, g), color="light", width=0.5, layer=BACK)
        c.text((1.35, f(0, g)[1]), f"{g:,}", pos="left", gap=0)
    f.curve((list(WEEKS), list(MASS)), color="mutedtext", dash="dotted")
    for t, g in zip(WEEKS, MASS, strict=True):
        c.circle(f(t, g), 0.09, fill=RUST if t == 28 else CHAIN, color=RUST if t == 28 else CHAIN, width=0.4)
    c.text((1.5, 5.65), "mass of the pan, g", pos="right", gap=0)
    c.text((6.0, 0.35), "week", pos="center")
