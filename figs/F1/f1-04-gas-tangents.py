"""F1, Chapter 4, fig:slo-gas-tangents. The volume of a gas against its pressure, with the slope at three pressures."""

from _f1_04 import AIR, NRT, OTHER, SLOPE, THIRD

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

AT = ((0.5, SLOPE, 0.17), (1.0, OTHER, 0.42), (2.0, THIRD, 0.8))    # bar, colour, half of the drawn line in bar
assert [round(-NRT / p**2, 1) for p, _, _ in AT] == [-99.2, -24.8, -6.2]


@figure("f1-04-gas-tangents", size=(WIDE, 2.8), kind="graph",
        alt="The volume of one mole of gas in litres against the pressure in bar, a curve that falls steeply and then gets flat. Three "
            "lines touch it. At 0.5 bar the slope is minus 99.2, at 1 bar minus 24.8, and at 2 bar minus 6.2 litres per bar.")
def gas_tangents(c):
    f = ph.Frame(c, (0, 3), (0, 75), box=(0, 0, 11.6, 6.0))
    f.axes("", "", "", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(0, 25, 50, 75), over=0.3)
    c.curve(f.fn(lambda p: NRT / p, NRT / 75, 3), color=AIR, width=1.6)
    for p, colour, half in AT:
        v, s = NRT / p, -NRT / p**2
        c.segment(f(p - half, v - s * half), f(p + half, v + s * half), color=colour, width=1.2)
        c.point(f(p, v), color=colour, r=2.6)
        c.text(f(p + 0.07, v + 4), f"−{-s:.1f} L/bar", pos="right", color=colour, gap=0)
    c.text((0.1, 6.6), "volume (L)", pos="right", gap=0)
    c.text((11.6, -1.25), "pressure (bar)", pos="left", gap=0)
