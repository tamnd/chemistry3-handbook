"""P5, Chapter 1, fig:wlt-check-read-the-axes. A spectrum without its name."""

from _p5_01 import FULL, Frame, base, co_comb, figure, page, say

H = 2.6


@figure("p5-01-check-read-the-axes", size=(FULL, H), kind="graph",
        alt="A spectrum over the wavelength from 4.45 to 4.95 micrometres. The upright axis is the share that passes, from 0 to 1. About fifty narrow lines hang down in two groups, with a small free place between them near 4.67 micrometres.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (4.45, 4.95), (0, 1.05), (1.0, 1.2, 12.9, 5.6))
    f.axes("", "", xticks=(), yticks=(0, 0.5, 1), over=(0.3, 0.2))
    base(c, f, "wavelength, µm", (4.5, 4.6, 4.7, 4.8, 4.9), over=0.3, drop=0.75)
    say(c, 0.1, 6.15, "share that passes", color="mutedtext")
    c.segment(f(4.45, 1), f(4.95, 1), width=1.0)
    for _, place, s in co_comb():
        w = 1e4 / place
        if 4.45 < w < 4.95:
            c.path([f(w - 0.0011, 1), f(w, 1 - 0.8 * s), f(w + 0.0011, 1)], width=0.9)
