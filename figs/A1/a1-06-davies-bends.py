"""A1, Chapter 6, fig:act-davies. The rule of Davies and the limiting law for one, two and three charges, with table salt.
The moving figure is interactive/gamma-slider."""

from _a1_06 import ONE, STRUT, THREE, TWO, W, davies, dot, limiting, measured, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-davies-bends", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="The activity coefficient against the ionic strength from 0 to 1 mol/L. For each of one, two and three charges a solid curve of Davies falls fast, gets flat and rises a little, and "
            "a dashed curve of the limiting law goes on falling. Dots for table salt lie near the upper solid curve up to 0.4.")
def bends(c):
    page(c, FULL, 2.95)
    f = ph.Frame(c, (0, 1), (0, 1), box=(1.4, 1.15, W - 2.7, 6.6))
    f.axes("", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1.0"), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1),
           yticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1.0"), grid=True)
    c.text((6.1, 0.3), STRUT + "ionic strength in mol/L", color="mutedtext")
    c.text((1.4, 7.05), r"$\gamma$", pos="right", gap=0)
    xs = [(k / 150) ** 2 for k in range(151)]
    for z, ink, name in ((1, ONE, "one charge"), (2, TWO, "two charges"), (3, THREE, "three charges")):
        c.path(f.pts(xs, [davies(z, x) for x in xs]), color=ink, width=1.7)
        c.path(f.pts(xs, [limiting(z, x) for x in xs]), color=ink, width=1.1, dash="dashed")
        c.text(f(1, davies(z, 1)), STRUT + name, pos="right", color=ink)
    for m, g in zip(*measured("nacl"), strict=True):
        if m <= 1:
            dot(c, *f(m, g), "ink", 0.09)
    c.text(f(1, 0.657), STRUT + "table salt", pos="right")
    c.text(f(0.985, limiting(1, 0.985)), STRUT + "dashed: limiting law", pos="below left", color="mutedtext", gap=5)
