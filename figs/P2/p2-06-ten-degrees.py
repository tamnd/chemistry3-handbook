"""P2, Chapter 6, fig:fas-ten-degrees. "Twice as fast for ten degrees" is true for one height of the hill only."""

import math

from _p2_06 import EA, MARK, N2O5, R, ZERO_C

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

COLD, WARM = ZERO_C + 25, ZERO_C + 35


def factor(ea):
    """How many times larger k is at 35 °C than at 25 °C, for an activation energy in kJ/mol."""
    return math.exp(ea / R * (1 / COLD - 1 / WARM))


EA_2 = math.log(2) / math.log(factor(1))
assert round(EA_2) == 53 and round(factor(EA), 1) == 3.9


@figure("p2-06-ten-degrees", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="A graph of the factor by which a reaction gets faster from 25 to 35 degrees Celsius against its "
            "activation energy. The curve climbs from 1 at 0. It is 2 at 53 kilojoule per mole and 3.9 at 103, the "
            "value of N2O5.")
def ten_degrees(c):
    pl.plot_frame(c, 0, 120, 1, 5, x=r"E_\mathrm{a}", y=r"k_{35}/k_{25}", xunit="kJ/mol", xticks=range(0, 121, 20),
                  yticks=range(1, 6))
    c.curve([(x, factor(x)) for x in range(121)], color=MARK, width=1.4)
    for x, colour, words, number in ((EA_2, MARK, "twice as fast", f"{EA_2:.0f}"), (EA, N2O5, "", f"{EA:.0f}")):
        c.path([(x, 1), (x, factor(x)), (0, factor(x))], color=colour, width=0.7, dash="dashed")
        c.point((x, factor(x)), color=colour, r=2.6)
        c.label((x + 1.5, 1.2), number, pos="right", color=colour, gap=0)
        if words:
            c.text((3, factor(x) + 0.22), words, pos="right", color=colour, gap=0)
    c.label((3, factor(EA) - 0.22), rf"\mathrm{{N_2O_5}}{{:}}\ {factor(EA):.1f}", pos="right", color=N2O5, gap=0)
