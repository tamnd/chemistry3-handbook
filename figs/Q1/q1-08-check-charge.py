"""Q1, Chapter 8, fig:hli-check-charge. Three clouds for the first question of the check."""

from _q1_08 import BOHR, GREY, INK, MOST, SQUARE, frame, page, radial, text

from chb.figlib import figure

H = 2.5
CLOUDS = (("A", 1.1, GREY, "solid", 70), ("B", 2.6, GREY, "dashed", 26), ("C", 1.6875, SQUARE, "solid", 42))


@figure("q1-08-check-charge", size=(MOST, H), kind="graph",
        alt="Three hills A, B and C against the distance from the nucleus. The top of B is nearest to the nucleus, at 20 picometres, and it is the highest. The top of C is at 31 picometres. The hill of A is the lowest and widest, with its top at 48 picometres.")
def check(c):
    page(c, MOST, H)
    f = frame(c, (0, 200), (0, 2.8), (1.15, 0.95, 10.8, 5.5))
    f.axes("r", r"\mathrm{chance\ for\ each\ pm}", "pm", r"\%", xticks=(0, 50, 100, 150, 200), yticks=(0, 1, 2), over=0.3)
    for name, z, col, dash, at in CLOUDS:
        g = lambda r, z=z: 100 * radial(r / BOHR, z) / BOHR
        f.curve(g, 0, 200, color=col, width=1.8, dash=dash)
        text(c, *f(at, g(at)), name, INK, "above right", gap=2, size="")
