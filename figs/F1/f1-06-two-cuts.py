"""F1, Chapter 6, fig:var-two-cuts. The surface of the gas with a cut at 20 L and a cut at 300 K."""

from _f1_06 import HOLD_T, HOLD_V, T0, V0, gas_surface, line

from chb.figlib import FILL, WIDE, figure


@figure("f1-06-two-cuts", size=(WIDE, 3.2), kind="graph",
        alt="The sheet of the pressure over temperature and volume, with two upright cuts. The cut at a volume of 20 litres has a "
            "straight upper edge that rises with the temperature. The cut at 300 kelvin has a bent upper edge that falls with the "
            "volume. The two edges cross at the point 300 kelvin and 20 litres.")
def two_cuts(c):
    s = gas_surface(c, k=(0.93, 0.72))
    for ends, color in ((((200, V0), (400, V0)), HOLD_V), (((T0, 10), (T0, 30)), HOLD_T)):
        way = line(*ends)
        c.path([s.at(*q) for q in way] + [s.at(*ends[1], 0), s.at(*ends[0], 0)], closed=True, fill=color, color=None, opacity=0.16, layer=FILL)
        s.curve(way, color=color, width=2.0)
        s.curve(ends, 0, color=color, width=0.8, dash="dashed")
    c.point(s.at(T0, V0), r=2.4)
    c.text(s.at(400, V0), "20 L", pos="left", color=HOLD_V, halo=True)
    c.text(s.at(T0, 10), "300 K", pos="above", color=HOLD_T, halo=True)
