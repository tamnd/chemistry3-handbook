"""A3, Chapter 7, fig:ift-two-colours. Eight waves against nine: the sum swells and fades."""

from _a3_07 import ONE, TWO, curve, foothold, frame, line, page, say, total
from chb.figlib import FULL, figure


@figure("a3-07-two-colours-beat", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Three curves over a path difference from 0 to 160 micrometres. The first is an even wave with 1000 waves per centimetre, the second one with 1125. "
            "Their sum is large at 0, 80 and 160 micrometres and nearly flat at 40 and 120.")
def two_colours_beat(c):
    page(c, FULL, 3.0)
    for y, tall, lines, hue, words in ((6.75, 0.42, [(1000, 1)], ONE, "1000"), (5.45, 0.42, [(1125, 1)], TWO, "1125"), (3.05, 1.35, [(1000, 1), (1125, 1)], "ink", "sum")):
        top = sum(h for _, h in lines)
        g = frame(c, (0, 160), (-top, top), (1.5, y - tall, 13.1, y + tall))
        line(c, g, 0, 0, 160, 0)
        curve(c, g, lambda t, s=lines: total(s, 1e-4 * t), hue, 1.2, n=1200)
        say(c, 1.25, y, words, pos="left", hue=hue)
    for t, words in ((0, "in step"), (40, "out of step"), (80, "in step"), (120, "out of step")):
        x = g(t, 0)[0]
        if t:
            c.segment((x, 1.35), (x, 7.25), color="muted", width=0.8, dash="dashed")
        say(c, x + (0.55 if not t else 0), 1.2, words, small=True, hue="muted")
    g = frame(c, (0, 160), (0, 1), (1.5, 0.95, 13.1, 1.2))
    foothold(c, g, (0, 40, 80, 120, 160), drop=0.32)
    say(c, 13.1, 0.2, "path difference in micrometres", pos="left", small=True, hue="muted")
