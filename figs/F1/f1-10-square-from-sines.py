"""F1, Chapter 10, fig:wav-square-from-sines. A square wave and the sums of 1, 2, 4 and 50 sines."""

import math

import numpy as np

from _f1_10 import SUM
from _f1_10b import square

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-10-square-from-sines", size=(FULL, 3.3), kind="graph",
        alt="Four graphs of one and a half periods of a square wave between minus 1 and 1, each with a sum of sines. One sine is a round hill, two "
            "sines have a dent at the top, four sines have a wavy roof, and fifty sines follow the square but for thin spikes at the corners.")
def square_from_sines(c):
    for k, (n, words) in enumerate(((1, "1 sine"), (2, "2 sines"), (4, "4 sines"), (50, "50 sines"))):
        x0, y0 = 7.3 * (k % 2), 3.9 * (1 - k // 2)
        f = ph.Frame(c, (0, 1.5), (-1.3, 1.3), box=(x0, y0, x0 + 6.3, y0 + 2.9))
        f.axes("", "", "", "", xticks=(0, 0.5, 1, 1.5), xticklabels=[""] * 4, yticks=(-1, 0, 1), xat=0)
        c.path([f(x, y) for x, y in ((0, 0), (0, 1), (0.5, 1), (0.5, -1), (1, -1), (1, 1), (1.5, 1), (1.5, 0))], color="muted", width=2.6, opacity=0.45)
        x = np.linspace(0, 1.5, 200 if n < 5 else 1500)
        c.curve(f.pts(x, square(2 * math.pi * x, n)), color=SUM, width=1.4 if n < 5 else 0.9)
        c.text(f(0.75, 1.0), words, pos="center", gap=0)
    c.view(-0.5, 14.1, -0.1, 7.2)
