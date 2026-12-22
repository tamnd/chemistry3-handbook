"""P1, Chapter 6, fig:orb-density-times-shell. The density of 1s falls, the room of a shell of 1 pm grows, and the product
has its highest point at the radius of Bohr."""

from _p1_06 import A0
from _p1_06b import BROWN, TEAL
from _p1_06c import density, shell

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

peak = max(range(200, 1500), key=lambda k: shell(k / 10) * density(k / 10)) / 10
assert abs(peak - A0) < 0.1


@figure("p1-06-density-times-shell", size=(FULL, 2.0), kind="graph", aspect="auto",
        alt="Three graphs side by side against the distance from 0 to 250 picometres. The first, the density, starts at 2.1 "
            "millionths and falls steeply. The second, the room in a shell of one picometre, starts at zero and climbs ever "
            "faster. The third is the product, the number of dots in the shell out of 10,000: it starts at zero, reaches 102 "
            "at 53 picometres and then dies away slowly.")
def density_times_shell(c):
    w, h, gap = 3.55, 2.9, 1.25
    parts = ((lambda r: 1e6 * density(r), 2.4, (0, 1, 2), "density", "millionths per pm³", TEAL),
             (lambda r: shell(r) / 1e5, 8.0, (0, 4, 8), "room of the shell", "in 100,000 pm³", BROWN),
             (lambda r: 1e4 * shell(r) * density(r), 115, (0, 50, 100), "dots in the shell", "out of 10,000", "ink"))
    for k, (f, top, ticks, one, two, col) in enumerate(parts):
        x = k * (w + gap)
        g = ph.Frame(c, (0, 250), (0, top), box=(x, 0, x + w, h))
        g.axes("", "", xticks=(0, 100, 200), yticks=ticks)
        g.curve(f, 0, 250, color=col, width=1.6)
        c.text((x + w / 2, h + 0.75), one, pos="center", gap=0, color=col)
        c.text((x + w / 2, h + 0.35), two, pos="center", gap=0, size="footnotesize")
        if k < 2:
            c.text((x + w + 0.42, h + 0.75), "×" if k == 0 else "=", pos="center", gap=0)
        else:
            p = g(A0, f(A0))
            c.points([p], color="ink", r=2.2)
            c.segment(p, g(A0, 0), color="ink", width=0.6, dash="dashed")
            c.text(g(60, 8), "53 pm", pos="right", gap=1, size="footnotesize")
    c.text((1.5 * w + gap, -0.45), "distance from the nucleus in pm", pos="below", gap=3)
