"""S14, Chapter 9, fig:gec-argon-valley. The valley of two hydrogen atoms and the valley of two argon atoms, each on its own scale."""

from _s14 import MARK, morse, well
from _s14_09 import HOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DEEP, SHALLOW = 4.52, 0.0123                       # eV: H2 of Chapter 1, Ar2 of patkowski2010
assert round(DEEP / SHALLOW, -1) == 370


def argon(d):
    """The simple curve of 12 and 6 through the measured bottom."""
    s = (376 / d) ** 6
    return SHALLOW * (s * s - 2 * s)


assert abs(argon(376) + SHALLOW) < 1e-12


@figure("s14-09-argon-valley", size=(FULL, 2.75), panels=2, kind="graph",
        alt="Two graphs of the energy against the distance. (a) Two hydrogen atoms: a narrow valley at 74 pm, 4.52 eV deep, on a scale from -5 to 2 eV. (b) Two argon "
            "atoms: a wide valley at 376 pm, 0.0123 eV deep, on a scale from -0.015 to 0.006 eV.")
def valleys(a, b):
    a.caption, b.caption = "two H atoms, with a bond", "two Ar atoms, no bond"
    f = ph.Frame(a, (0, 800), (-5, 2), box=(0, 0, 3.75, 4.2))
    f.axes("d", "E", "pm", "eV", xticks=(200, 400, 600), yticks=(-4, -2, 0, 2), grid=False)
    well(f, morse(74, DEEP, 0.0194), 30, 790, colour=HOT, length=74)
    a.text(f(120, -4.52), "4.52 eV deep", pos="right", color=HOT, size="small")
    g = ph.Frame(b, (0, 800), (-0.015, 0.006), box=(0, 0, 3.75, 4.2))
    g.axes("d", "E", "pm", "eV", xticks=(200, 400, 600), yticks=(-0.015, -0.010, -0.005, 0, 0.005),
           yticklabels=("$-0.015$", "$-0.010$", "$-0.005$", "0", "0.005"), grid=False)
    well(g, argon, 300, 790, colour=MARK, length=376)
    b.text(g(430, -0.0128), "0.0123 eV deep", pos="right", color=MARK, size="small")
    for c in (a, b):
        c.fixed = 1.0
        c.view(-1.3, 5.1, -0.75, 5.1)
