"""F1, Chapter 6, fig:var-slope-directions. From one state in two directions: two slopes with the temperature."""

from _f1_06 import HOLD_P, HOLD_V, P0, SLOPE_T, SLOPE_V, SLOPE_VT, T0, V0, Surface, line, p

from chb.figlib import WIDE, figure

A, B, C = (T0, V0), (345.0, V0), (345.0, V0 * 345 / T0)          # the start, 45 K more at one volume, 45 K more at one pressure
assert abs(p(*C) - P0) < 1e-12 and abs(SLOPE_T + SLOPE_V * SLOPE_VT / 1000) < 1e-9


@figure("f1-06-slope-directions", size=(WIDE, 3.0), kind="graph",
        alt="A piece of the surface of the pressure over temperature and volume. From the state of 300 kelvin and 20 litres a red-brown line "
            "climbs with the volume held, and a violet line runs level with the pressure held. Both reach 345 kelvin.")
def slope_directions(c):
    s = Surface(c, p, (290, 355), (18.5, 25), (0.85, 1.6), size=(4.6, 4.6, 3.3))
    s.floor((300, 345), (20, 23), "$T$ (K)", "$V$ (L)", xat=290, yat=25)
    s.mesh(nx=7, ny=7, k=(0.93, 0.72))
    for end, color in ((B, HOLD_V), (C, HOLD_P)):
        way = line(A, end)
        s.curve(way, color=color, width=2.2)
        c.arrow(s.at(*way[-3]), s.at(*way[-1]), color=color, width=2.2)
    c.segment(s.at(*A, 0.85), s.at(*A), width=0.8, dash="dotted")
    c.point(s.at(*A), r=2.8)
    c.text(s.at(*A), "300 K, 20 L", pos="right", halo=True, gap=5)
    c.text(s.at(330, 20), f"{SLOPE_T:.2f} mbar/K", pos="above right", color=HOLD_V, halo=True, gap=4)
    c.text(s.at(331, 331 / 15), "0", pos="below", color=HOLD_P, halo=True, gap=5)
