"""A1, Chapter 12, fig:elc-check-sure. The error of the activity against the error of the pH and of the voltage."""

from _a1_12 import ANALYTE, S, STRUT, TITRANT, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-12-check-how-sure", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two rising curves. For one charge the error is 4.7 percent at 0.02 units and 26 percent at 0.10. For two charges it is 9.6 and 58 percent. A second scale on top has the voltage from 0 to 5 mV.")
def sure(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 0.105), (0, 62), box=(1.5, 1.1, W - 0.6, 5.7))
    f.axes("", "", xticks=[k / 50 for k in range(6)], xticklabels=("0", "0.02", "0.04", "0.06", "0.08", "0.10"), yticks=range(0, 61, 10))
    for k in range(105):
        if k % 10 == 0:
            c.path([f(k / 1000, 0), f(k / 1000, 60)], color="light", width=0.5, layer=0)
    for y in range(5, 60, 10):
        c.path([f(0, y), f(0.105, y)], color="light", width=0.5, layer=0)
    c.text((W - 0.6, 0.3), STRUT + "error of the pH", pos="left", gap=0)
    c.text((1.62, 5.5), STRUT + "error of the activity in percent", pos="right", gap=0)
    c.text((W - 0.6, 7.0), STRUT + "error of the voltage in mV", pos="left", gap=0)
    c.segment((1.5, 6.05), f(0.105, 0) * (1, 0) + (0, 6.05), color="ink", width=1.0)
    for v in range(6):
        x = f(v / S, 0)[0]
        c.segment((x, 5.95), (x, 6.15), color="ink", width=1.0)
        c.text((x, 6.42), f"{v}", size="footnotesize")
        if v:
            c.path([(x, 1.1), (x, 5.95)], color="muted", width=0.5, dash="dotted", layer=0)
    for z, ink, words, at in ((1, ANALYTE, "one charge", 0.085), (2, TITRANT, "two charges", 0.062)):
        g = lambda x, z=z: 100 * (10 ** (z * x) - 1)
        c.path(f.fn(g, 0, 0.1), color=ink, width=1.8)
        c.text(f(at, g(at)), STRUT + words, pos="above left", gap=4, color=ink)
