"""P1, Chapter 3, fig:lim-chimney. Carbon dioxide and oxygen in the dry gas of a chimney, against the air of the burner."""

from _p1_03 import CO2

from chb.figlib import figure
from chb.figlib import physics as ph

OXYGEN, AIR = "#BE123C", 0.2095                       # AIR is the share of oxygen in dry air, as a part of 1


def dry(times):
    """Percent of CO2 and of O2 in the dry gas when methane gets `times` as much air as it needs, and burns completely."""
    oxygen = 2 * times
    other = oxygen * (1 - AIR) / AIR
    total = 1 + (oxygen - 2) + other
    return 100 / total, 100 * (oxygen - 2) / total


assert [round(v, 1) for v in dry(1)] == [11.7, 0.0] and [round(v, 1) for v in dry(1.2)] == [9.6, 3.8]
assert [round(v, 1) for v in dry(2)] == [5.5, 11.1] and round(2 / AIR, 1) == 9.5
ALT = ("A graph of the percentage in the dry gas of a chimney against the air, from 1 to 2 times what methane needs. "
       "Carbon dioxide falls from 11.7 to 5.5 percent. Oxygen rises from zero to 11.1 percent.")


@figure("p1-03-chimney", size=(4.6, 2.5), alt=ALT, kind="graph", aspect="auto")
def chimney(c):
    ph.plot_frame(c, 1, 2.05, 0, 13, xticks=[1, 1.2, 1.4, 1.6, 1.8, 2], yticks=[0, 2, 4, 6, 8, 10, 12],
                  x="\\mathrm{air\\ given} / \\mathrm{air\\ needed}", y="\\mathrm{share}", yunit="\\%")
    c.function(lambda t: dry(t)[0], 1, 2, color=CO2, width=1.6)
    c.function(lambda t: dry(t)[1], 1, 2, color=OXYGEN, width=1.6)
    c.text((1.1, 11.5), "carbon dioxide", color=CO2, pos="right")
    c.text((1.72, 10.7), "oxygen", color=OXYGEN, pos="left")
