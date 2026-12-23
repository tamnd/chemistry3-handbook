"""F1, Chapter 10, fig:wav-same-points. Tones of 2 Hz and 12 Hz, read every 0.1 s, in both shadows."""

import numpy as np

from _f1_10 import FIRST, SECOND, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

N = np.arange(7) * 0.1
assert np.allclose(np.exp(1j * TURN * 2 * N), np.exp(1j * TURN * 12 * N))


@figure("f1-10-same-points", size=(FULL, 2.3), kind="graph",
        alt="Two graphs over 0.6 s. In each a slow wave of 2 Hz and a fast wave of 12 Hz cross at the seven readings, which lie 0.1 s apart. The "
            "left graph has cosines and the right one has sines.")
def same_points(c):
    x = np.linspace(0, 0.6, 600)
    for x0, part, words in ((0, np.real, "(a) the first shadow"), (7.8, np.imag, "(b) the second shadow")):
        f = ph.Frame(c, (0, 0.6), (-1.15, 1.15), box=(x0, 0, x0 + 6.0, 3.6))
        f.axes("t", "", "s", "", xticks=(0, 0.2, 0.4, 0.6), yticks=(-1, 0, 1), xat=-1.15, over=(0.2, 0.15))
        c.curve(f.pts(x, part(np.exp(1j * TURN * 12 * x))), color=SECOND, width=1.0)
        c.curve(f.pts(x, part(np.exp(1j * TURN * 2 * x))), color=FIRST, width=1.8)
        c.points([f(a, b) for a, b in zip(N, part(np.exp(1j * TURN * 2 * N)), strict=True)], color="ink", r=3.2)
        c.text((x0 + 3.0, 4.15), words, pos="center", gap=0)
    c.view(-0.7, 15.2, -0.6, 4.4)
