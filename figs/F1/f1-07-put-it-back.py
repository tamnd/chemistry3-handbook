"""F1, Chapter 7, fig:req-put-it-back. Three guesses for the bottle, each with the slopes that the rule asks for."""

import math

from _f1_07 import B, C, FIELD, K2, short_line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GUESSES = (("guess 1", lambda t: 100 * (1 - K2 * t), False), ("guess 2", lambda t: 100 / (1 + K2 * t), False),
           ("guess 3", lambda t: 100 * math.exp(-K2 * t), True))


@figure("f1-07-put-it-back", size=(FULL, 2.6), kind="graph",
        alt="Three graphs over 12 hours, each with a curve from 100 and four short lines on it. In the first, a straight line falls "
            "below the axis and the short lines cross it. In the second the short lines are steeper than the curve. In the third "
            "the short lines lie along the curve.")
def put_it_back(c):
    for i, (words, guess, right) in enumerate(GUESSES):
        f = ph.Frame(c, (0, 12), (-40, 105), box=(6.9 * i, 0, 6.9 * i + 5.5, 6.0))
        c.segment(f(0, 0), f(12.4, 0), width=0.9)
        c.segment(f(0, -40), f(0, 108), width=0.9)
        for y in (0, 50, 100):
            c.segment(f(0, y), f(0.25, y), width=0.8)
            c.text(f(0, y), str(y), pos="left", gap=3)
        for t in (6, 12):
            c.segment(f(t, 0), f(t, 3), width=0.8)
            c.text(f(t, 0) if guess(t) > 0 else f(t, 4), f"{t} h", pos="below" if guess(t) > 0 else "above", gap=3)
        c.curve(f.fn(guess), color=C if right else B, width=1.6)
        for t in (1.2, 4, 7.2, 10.4):
            y, h = guess(t), 1e-5
            slope = (guess(t + h) - guess(t - h)) / (2 * h)
            assert (abs(slope + K2 * y) < 1e-6) == right      # only the third one obeys the rule
            short_line(c, f, t, y, -K2 * y, length=1.35, color=FIELD, width=1.5)
            c.points([f(t, y)], color=FIELD, r=2.2)
        c.text(f(5.6, 98), words + (": yes" if right else ": no"), pos="right", gap=0, color=C if right else B)
    c.view(-0.9, 20.2, -0.2, 6.5)
