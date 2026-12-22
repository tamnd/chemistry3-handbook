"""F1, Chapter 6, fig:var-surface. The pressure of one mole of gas as a height over the map of temperature and volume."""

from _f1_06 import HOLD_V, P0, T0, V0, gas_surface

from chb.figlib import WIDE, figure


@figure("f1-06-surface", size=(WIDE, 3.2), kind="graph",
        alt="A bent sheet over a floor. The floor has the temperature from 200 to 400 kelvin along one edge and the volume from 10 "
            "to 30 litres along the other. The height is the pressure. The sheet climbs to the corner where the gas is hot and "
            "has little room, up to 3.3 bar. Over the point 300 kelvin and 20 litres a stem goes up to the sheet, at 1.25 bar.")
def surface(c):
    s = gas_surface(c)
    c.segment(s.at(T0, V0, 0), s.at(T0, V0), color=HOLD_V, width=1.2, dash="dashed")
    c.point(s.at(T0, V0, 0), color=HOLD_V, hollow=True)
    c.point(s.at(T0, V0), color=HOLD_V)
    c.text(s.at(T0, V0), f"{P0:.2f} bar", pos="above", color=HOLD_V, halo=True)
