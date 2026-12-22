"""P2, Chapter 9, fig:buf-duel-curves. Three beakers take a strong acid, one millimole after the other."""

from _p2_09 import ethanoate, ph_of

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def water(n):
    """The pH of 100 mL of water after n mL of strong acid with 1.0 mol/L."""
    return ph_of(-n / (100 + n), [])


def buffer(each, n):
    """The same for 100 mL with `each` mmol of both partners."""
    return ethanoate(each, each, -n, 100 + n)


assert [round(water(n), 2) for n in (0, 1, 2, 10)] == [7.00, 2.00, 1.71, 1.04]
assert [round(buffer(10, n), 2) for n in (0, 1, 2, 5, 8, 10, 11, 15)] == [4.76, 4.67, 4.58, 4.28, 3.81, 2.75, 2.03, 1.36], [
    round(buffer(10, n), 2) for n in (0, 1, 2, 5, 8, 10, 11, 15)]
assert [round(buffer(1, n), 2) for n in (0, 1, 2)] == [4.76, 3.24, 2.01], [round(buffer(1, n), 2) for n in (0, 1, 2)]


@figure("p2-09-duel-curves", size=(FULL, 3.1), kind="graph", aspect="auto",
        alt="The pH against the amount of strong acid added to 100 mL. Water falls at once from 7 to 2 with the first "
            "millimole and ends near 1. A buffer with 1 mmol of each partner starts at 4.76 and is at 2 after two "
            "millimoles. A buffer with 10 mmol of each goes down slowly to 3.8 at 8 mmol, breaks at 10 mmol, and is at 2 "
            "after 11 mmol.")
def duel_curves(c):
    pl.plot_frame(c, 0, 16, 0, 8, x="\\mathrm{strong\\ acid\\ added}", y="\\mathrm{pH}", xunit="mmol", xticks=range(0, 17, 2),
                  yticks=range(0, 9, 2))
    fine = [k / 100 for k in range(0, 300)] + [3 + k / 20 for k in range(0, 261)]
    for f, style in ((water, "dotted"), (lambda n: buffer(1, n), "dashed"), (lambda n: buffer(10, n), "solid")):
        c.curve([(n, f(n)) for n in fine], color="accent", width=1.6, dash=None if style == "solid" else style)
    for each, at in ((1, 1), (10, 10)):
        c.segment((at, 0), (at, buffer(each, at)), color="muted", width=0.7, dash="dashed")
        c.point((at, buffer(each, at)), color="ink", r=2.6)
    c.label((0.25, 6.6), "\\mathrm{water}", pos="right", tick=True, gap=2)
    c.label((1.0, 3.35), "1+1\\ \\mathrm{mmol}", pos="right", tick=True, gap=4)
    c.label((5, 4.4), "10+10\\ \\mathrm{mmol}", pos="above right", tick=True, gap=3)
    c.label((10, 2.9), "\\mathrm{the\\ base\\ is\\ used\\ up}", pos="right", tick=True, gap=6)
