"""F1, Chapter 10, fig:wav-tone-bars. The amplitudes of the tones of a square wave."""

from _f1_10 import SUM
from _f1_10b import SHARES

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-10-tone-bars", size=(WIDE, 2.4), kind="graph",
        alt="Bars at 1, 3, 5, 7 and 9 swings in one period with the heights 1.27, 0.42, 0.25, 0.18 and 0.14. There are no bars at 2, 4, 6 and 8.")
def tone_bars(c):
    f = ph.Frame(c, (0, 10), (0, 1.4), box=(0, 0, 10, 3.6))
    f.axes("", "", "", "", xticks=range(1, 10), yticks=(0, 0.5, 1), over=(0.2, 0.45))
    for k, a in enumerate(SHARES):
        n = 2 * k + 1
        c.polygon([f(n - 0.22, 0), f(n + 0.22, 0), f(n + 0.22, a), f(n - 0.22, a)], fill=SUM, color="none", width=0)
        c.text(f(n, a), f"{a:.3f}", pos="above", gap=3, color=SUM)
    c.text(f(0, 1.4) + (0.15, 0.4), "amplitude", pos="right", gap=2)
    c.text((5.0, -0.95), "swings in one period of the square", pos="center", gap=0)
    c.view(-0.8, 10.6, -1.2, 4.2)
