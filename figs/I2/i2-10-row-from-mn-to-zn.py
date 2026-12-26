"""I2, Chapter 10, fig:stb-row. log K1 of Mn, Fe, Co, Ni, Cu, Zn with en and with EDTA at 25 °C and ionic strength 0 (minteq.v4.dat)."""
from _i2 import page
from _i2_10 import ROWS, SIX, Frame

from chb.figlib import FULL, figure

H = 2.9
SET = (("EDTA", "#7C3AED", 4.55, 21.3), ("en", "#1D4ED8", 4.55, 11.6))


@figure("i2-10-row-from-mn-to-zn", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two curves over manganese, iron, cobalt, nickel, copper and zinc. The one for en climbs from 2.74 to 10.5 at copper and falls to 5.66 at "
            "zinc. The one for EDTA lies about 10 to 13 higher, climbs from 15.6 to 20.5 and falls to 18.0.")
def row(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 0.75, 13.0, 6.5, (0.6, 6.4), (0, 22))
    f.axes(range(1, 7), [0, 5, 10, 15, 20], xl=[rf"\mathrm{{{m}^{{2+}}}}" for m in SIX])
    c.label((1.5, 6.85), r"\log K_1", pos="right", gap=0)
    for name, hue, x, y in SET:
        v = ROWS[name]
        assert max(v) == v[4] and v[4] > v[3] > v[2] > v[1] > v[0]
        c.path([f.at(k + 1, a) for k, a in enumerate(v)], color=hue, width=1.8)
        for k, a in enumerate(v):
            c.circle(f.at(k + 1, a), 0.1, fill=hue, color="white", width=0.8)
            if name == "en":
                p = f.at(k + 1, a)
                c.label((p[0], p[1] - 0.36), ("2.74", "4.26", "5.5", "7.32", "10.5", "5.66")[k], pos="center", gap=0, size="footnotesize", tick=True)
        c.text(f.at(1.0, v[0] + 1.6), name, pos="center", gap=0, color=hue)
