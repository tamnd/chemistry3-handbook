"""P7, Chapter 7, fig:btv-why-lead-can-store. Hydrogen at the potential of the lead plate, with two exchange currents."""

from _p7 import STRUT, ZINC, page
from _p7_07 import LADDER, TAFEL, names

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

PLATE = -356.0                                                         # mV against hydrogen, Volume P2
TABLE = dict(LADDER)


def lg(metal, mv):
    """lg of the size of the current in A/cm^2 at mv millivolts below the balance."""
    return TABLE[metal] - mv / TAFEL


assert round(10 ** lg("lead", PLATE) * 1e9, 1) == 1.0 and round(10 ** lg("platinum", PLATE), 1) == 0.8


@figure("p7-07-why-lead-can-store", size=(FULL, 3.1), kind="graph",
        alt="The size of the hydrogen current on an axis with powers of ten from ten to the minus 13 to 10 amperes for each square centimetre, against the "
            "potential from minus 0.5 to 0 volts. Two parallel lines rise to the left. A vertical line stands at minus 0.36 volts, the "
            "potential of the lead plate. It meets the line of platinum at 0.8 and the line of lead at ten to the minus 9.")
def store(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (-500, 0), (-13, 1), box=(1.6, 1.3, 11.0, 6.7))
    marks = range(-12, 1, 3)
    f.axes("", "", "", "", xticks=(-500, -400, -300, -200, -100, 0), xticklabels=("-0.5", "-0.4", "-0.3", "-0.2", "-0.1", "0"), yticks=marks,
           yticklabels=[f"10^{{{k}}}" if k else "1" for k in marks], over=0.15)
    names(c, f, "potential against the hydrogen electrode, V", "size of the hydrogen current, A/cm²", down=0.85, up=0.2)
    c.segment(f(PLATE, -13), f(PLATE, 1), color=ZINC, width=2.2)
    for metal, ink, dash in (("platinum", "ink", "dashed"), ("lead", "accent", "solid")):
        c.segment(f(-500 if metal == "lead" else -480, lg(metal, -500 if metal == "lead" else -480)), f(0, lg(metal, 0)), color=ink, dash=dash, width=1.6)
        c.circle(f(PLATE, lg(metal, PLATE)), 0.1, color=ink, fill=ink, width=0.4, layer=MARK)
        c.text(f(0, lg(metal, 0)) + (0.2, 0), STRUT + metal, pos="right", color=ink, gap=0)
    c.text(f(PLATE, lg("platinum", PLATE)) + (0.15, 0.25), STRUT + "0.8", pos="right", gap=0)
    c.text(f(PLATE, lg("lead", PLATE)) + (0.15, 0.25), STRUT + r"$10^{-9}$", pos="right", color="accent", gap=0)
    c.text(f(PLATE, -6.0) + (0.15, 0), STRUT + "the lead plate", pos="right", gap=0)
