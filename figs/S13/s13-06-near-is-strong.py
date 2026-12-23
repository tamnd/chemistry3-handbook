"""S13, Chapter 6, fig:tea-near-is-strong. The pull between two charges falls to a quarter at twice the distance."""

from _s13 import ELECTRON, electron, page
from _s13_06 import core

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s13-06-near-is-strong", size=(FULL, 2.7), kind="graph",
        alt="The pull on an electron against its distance from the nucleus. At distance 1 the pull is 1. At distance 2 it is one "
            "quarter, at 3 one ninth and at 4 one sixteenth. Under the axis electrons stand at the four distances from a nucleus.")
def near(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 4.4), (0, 1.15), box=(1.2, 2.0, 11.4, 6.1))
    f.axes(r"\text{Distance}", r"\text{Pull}", "", "", xticks=(1, 2, 3, 4), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=["0", "", r"\tfrac12", "", "1"], grid=False)
    f.curve(lambda x: 1 / x**2, 0.94, 4.4, width=1.4)
    for x, words in ((1, "whole pull"), (2, "a quarter"), (3, "a ninth"), (4, "a sixteenth")):
        c.point(f(x, 1 / x**2), r=2.8)
        c.text(f(x, 1 / x**2), words, pos="above right", gap=2)
        electron(c, f(x, 0)[0], 0.75, 0.15)
    core(c, f(0, 0)[0], 0.75, 11, r=0.32)
    c.segment((f(0, 0)[0] + 0.32, 0.75), (f(4, 0)[0] - 0.15, 0.75), color=ELECTRON, width=0.4, dash="dotted")
