"""A1, Chapter 4, fig:spc-slider. The crowd of citric acid at pH 3, 5 and 7 over the curves of the shares. The still twin of
interactive/ph-slider-crowd."""

from _a1_04 import CITRIC, LINE, STRUT, bar, counts, frame, grid_crowd, page, shares

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PH = (3, 5, 7)
N = [counts(CITRIC, p) for p in PH]
assert N == [[57, 42, 1, 0], [0, 36, 62, 2], [0, 0, 20, 80]]


@figure("a1-04-ph-slider-crowd", size=(FULL, 3.25), aspect="auto", kind="graph",
        alt="Three crowds of a hundred dots at pH 3, 5 and 7. At pH 3 57 are whole and 42 have lost one proton. At pH 5 36 have lost one and 62 two. At pH 7 20 have "
            "lost two and 80 three. Below, the four curves of the shares against the pH with a line at each of the three values.")
def slider(c):
    page(c, FULL, 3.25)
    f = ph.Frame(c, (0, 9), (0, 100), box=(1.0, 0.95, 13.1, 3.0))
    f.axes("", "", "", "", xticks=range(10), yticks=(0, 50, 100), grid=True)
    for k in range(4):
        f.curve(lambda p, k=k: 100 * shares(CITRIC, p)[k], color=LINE[k], width=2.0)
    for i, (p, n) in enumerate(zip(PH, N, strict=True)):
        x0 = 1.0 + 4.25 * i
        frame(c, x0, 4.45, x0 + 3.13, 7.58, "")
        grid_crowd(c, x0 + 0.215, 4.665, n, cols=10, step=0.3, r=0.143, seed=i + 5)
        bar(c, x0, x0 + 3.13, 4.02, 0.3, [v / 100 for v in n])
        c.text((x0 - 0.1, 7.3), STRUT + f"pH {p}", pos="left") if i else c.text((x0 - 0.95, 7.3), STRUT + f"pH {p}", pos="right")
        c.segment(f(p, 0), f(p, 100), color="#B45309", width=1.5)
        c.path([f(p, 100), (f(p, 100)[0], 3.45), (x0 + 1.56, 3.75), (x0 + 1.56, 3.98)], color="#B45309", width=1.0)
    c.text((0.1, 3.3), STRUT + "\\%", pos="right", color="mutedtext")
    c.text((7.05, 0.2), "pH", color="mutedtext")
