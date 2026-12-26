"""A3, Chapter 7, fig:ift-check-far. Three instruments with three longest ways."""

from _a3_07 import ONE, THREE, TWO, frame, page, say, tint
from chb.figlib import FULL, figure


@figure("a3-07-check-how-far", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="A scale of the longest path difference with the marks 0.1, 1 and 10 centimetres. Instrument A stands at 0.1, B at 1 and C at 10.")
def check_how_far(c):
    page(c, FULL, 1.9)
    g = frame(c, (-1.35, 1.35), (0, 1), (0.8, 1.5, 12.7, 4.4))
    c.arrow((0.8, 1.5), (13.1, 1.5), color="ink", width=1.1)
    for t, name, words, hue in ((-1, "A", "0.1", ONE), (0, "B", "1", TWO), (1, "C", "10", THREE)):
        x = g(t, 0)[0]
        c.segment((x, 1.5), (x, 1.4), width=0.9)
        say(c, x, 1.1, words, small=True)
        c.rounded_rect(x - 0.7, 2.5, x + 0.7, 3.7, 0.12, color=hue, width=1.4, fill=tint(hue, 0.88))
        say(c, x, 3.1, name, bold=True, hue=hue)
        c.segment((x, 1.6), (x, 2.5), color=hue, width=1.0)
    say(c, 6.75, 0.45, "longest path difference in centimetres", small=True, hue="muted")
