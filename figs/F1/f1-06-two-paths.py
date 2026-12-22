"""F1, Chapter 6, fig:var-two-paths. Three ways of one gas from 10 L to 20 L, on the map of temperature and volume."""

from _f1_06 import HOLD_P, HOLD_T, HOLD_V, SURF, R
from _f1_06b import COLD, END, HOT, START, WAYS

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph


@figure("f1-06-two-paths", size=(WIDE, 2.95), kind="graph",
        alt="A map with the temperature from 0 to 700 kelvin across and the volume from 0 to 25 litres upwards, with thin lines of equal "
            "pressure. Way A goes straight up from 298 kelvin and 10 litres to 20 litres. Way B goes along a line of equal pressure to "
            "596 kelvin and 20 litres, and then straight back to 298 kelvin. Way C goes first to 149 kelvin at 10 litres, and then along "
            "another line of equal pressure to the same end.")
def two_paths(c):
    f = ph.Frame(c, (0, 700), (0, 25), box=(0, 0, 11.6, 6.4))
    f.axes("", "", "", "", xticks=(0, 100, 200, 300, 400, 500, 600, 700), yticks=(0, 5, 10, 15, 20, 25), over=0.3)
    for bar in (0.5, 1, 1.5, 2, 2.5, 3, 4):
        t = min(700, 25 * bar / R)
        c.segment(f(0, 0), f(t, R * t / bar), color=SURF, width=0.5, layer=BACK)
    for way, color in (("A", HOLD_T), ("B", None), ("C", None)):
        for a, b, held in WAYS[way]:
            c.segment(f(*a), f(*b), color=color or held, width=2.0)
            mid = [(q + r) / 2 for q, r in zip(a, b, strict=True)]
            ahead = [m + 0.04 * (r - q) for m, q, r in zip(mid, a, b, strict=True)]
            c.arrow(f(*mid), f(*ahead), color=color or held, width=2.0)
    for q in (START, END):
        c.point(f(*q), r=2.8)
    c.text(f(310, 13.6), "A", pos="right", color=HOLD_T, halo=True)
    c.text(f(470, 15.0), "B", pos="below right", color=HOLD_P, halo=True)
    c.text(f(450, 20), "B", pos="above", color=HOLD_V, halo=True)
    c.text(f(222, 10), "C", pos="below", color=HOLD_V, halo=True)
    c.text(f(215, 15.0), "C", pos="above left", color=HOLD_P, halo=True)
    c.text(f(*START), "start", pos="below right", halo=True)
    c.text(f(*END), "end", pos="above", halo=True, gap=4)
    c.text(f(*HOT), "596 K", pos="right", halo=True, gap=4)
    c.text(f(*COLD), "149 K", pos="left", halo=True, gap=4)
    c.text((0.1, 7.0), "volume (L)", pos="right", gap=0)
    c.text((11.6, -1.25), "temperature (K)", pos="left", gap=0)
