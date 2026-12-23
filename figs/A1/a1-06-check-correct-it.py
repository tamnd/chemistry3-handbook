"""A1, Chapter 6, fig:act-check-correct. The rule of Davies for one and two charges on a fine grid, to read from."""

from _a1_06 import ONE, STRUT, TWO, W, davies, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-check-correct-it", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The rule of Davies from 0 to 0.10 mol/L on a fine grid. The curve for one charge falls from 1 to 0.78, the curve for two charges from 1 to 0.37.")
def read(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 0.1), (0.3, 1), box=(1.4, 1.15, W - 2.5, 5.9))
    for k in range(29):
        c.path([f(0, 0.3 + 0.025 * k), f(0.1, 0.3 + 0.025 * k)], color="light", width=0.3, layer=0)
    f.axes("", "", xticks=[0.01 * k for k in range(11)], xticklabels=["0" if k == 0 else f"{0.01 * k:.2f}" if k % 2 == 0 or k == 5 else "" for k in range(11)],
           yticks=[0.3 + 0.1 * k for k in range(8)], yticklabels=[f"{0.3 + 0.1 * k:.1f}" for k in range(8)], grid=True)
    c.text((6.2, 0.3), STRUT + "ionic strength in mol/L", color="mutedtext")
    c.text((1.4, 6.35), r"$\gamma$", pos="right", gap=0)
    xs = [0.1 * (k / 100) ** 2 for k in range(101)]
    for z, ink, word in ((1, ONE, "one charge"), (2, TWO, "two charges")):
        c.path(f.pts(xs, [davies(z, x) for x in xs]), color=ink, width=1.6)
        c.text(f(0.1, davies(z, 0.1)), STRUT + word, pos="right", color=ink)
