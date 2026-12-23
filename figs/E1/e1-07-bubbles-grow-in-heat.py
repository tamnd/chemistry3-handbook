"""E1, Chapter 7, fig:bak-bubbles-grow-in-heat. One litre of gas with wet walls on its way from 25 to 95 °C, from iapws1992."""

from _e1_07 import page, ph, swollen

from chb.figlib import BACK, WIDE, figure, tint

H = 2.9
GAS, STEAM = "#1D4ED8", "#B45309"
AT = [25 + 0.5 * i for i in range(141)]
WHOLE = [swollen(t)[0] for t in AT]
DRY = [swollen(t)[1] for t in AT]
assert round(swollen(80)[0], 1) == 2.2 and round(swollen(90)[0], 1) == 3.8


@figure("e1-07-bubbles-grow-in-heat", size=(WIDE, H), kind="graph",
        alt="A graph of the volume against the temperature. One litre at 25 degrees grows to 1.6 L at 70 degrees, to 2.2 L at 80, to 3.8 L at 90 and to 7.3 L at 95 "
            "degrees. The dry gas alone grows only to 1.2 L; the rest is steam.")
def bubbles_grow(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (20, 100), (0, 8), box=(0.9, 1.0, 9.6, 6.4))
    f.axes("", "", xticks=(20, 40, 60, 80, 100), yticks=(0, 2, 4, 6, 8), over=(0.2, 0.25))
    c.text((0.9, 6.95), "volume (L)", pos="right", gap=2)
    c.text((9.9, 0.4), "temperature (°C)", pos="left", gap=0)
    low, high = [tuple(p) for p in f.pts(AT, DRY)], [tuple(p) for p in f.pts(AT, WHOLE)]
    foot = [tuple(f(95, 0)), tuple(f(25, 0))]
    c.path([*low, *foot], closed=True, color=None, fill=tint(GAS, 0.8), layer=BACK)
    c.path([*low, *reversed(high)], closed=True, color=None, fill=tint(STEAM, 0.75), layer=BACK)
    c.path(high, color="ink", width=1.8)
    c.path(low, color=GAS, width=1.0)
    for t, pos in ((25, "above"), (70, "above left"), (95, "left")):
        v = swollen(t)[0]
        c.point(f(t, v), r=2.2)
        c.text(f(t, v), f"{v:.1f} L", pos=pos, gap=4)
    c.text(f(45, 0.5), "dry gas", color=GAS)
    c.text(f(75, 4.0), "steam", color=STEAM)
    c.segment(f(79, 3.7), f(89, 2.4), color=STEAM, width=0.7)
