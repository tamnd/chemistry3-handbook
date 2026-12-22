"""F1, Chapter 10, fig:wav-fading-tone. A tone of 10 Hz that fades with 0.5 s."""

import math

from _f1_10 import FIRST, SECOND, TAU, TURN

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

assert round(math.exp(-1), 2) == 0.37 and round(math.exp(-3), 2) == 0.05


@figure("f1-10-fading-tone", size=(WIDE, 2.6), kind="graph",
        alt="A fast curve that swings between two dashed curves. The dashed curves come from plus and minus s zero and fall towards zero. At 0.5 s the "
            "height is 0.37, and at 1.5 s it is 0.05.")
def fading_tone(c):
    f = ph.Frame(c, (0, 2), (-1, 1), box=(0, 0, 10.4, 4.0))
    f.axes("t", "s", "s", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(-1, 0, 1), yticklabels=("-s_0", "0", "s_0"), xat=-1, over=(0.3, 0.4))
    c.curve(f.fn(lambda t: math.exp(-t / TAU) * math.cos(TURN * 10 * t), n=900), color=FIRST, width=1.1)
    for s in (1, -1):
        c.curve(f.fn(lambda t, s=s: s * math.exp(-t / TAU)), color=SECOND, width=1.2, dash="dashed")
    for t, dx, words in ((TAU, 0.06, "after τ: 0.37"), (3 * TAU, 0.0, "after 3τ: 0.05")):
        c.point(f(t, math.exp(-t / TAU)), color=SECOND, r=2.8)
        c.text(f(t + dx, math.exp(-t / TAU)), words, pos="above right" if dx else "above", gap=5, color=SECOND)
    c.view(-0.8, 11.6, -0.6, 4.7)
