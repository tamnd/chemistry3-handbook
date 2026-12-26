"""T1, Chapter 7, problem. Two tanks that make fresh water, and the scale of the salt."""

from _t1 import MASS, arrow, page, words
from _t1_07 import GREY, tank
from _t1_08 import dot

from chb.figlib import FULL, figure

H = 3.1
CASES = {"A": (35, 100, 38.9), "B": (70, 500, 140)}     # salt of the feed g/kg, steam kg/h, salt of the brine g/kg
for _f, _s, _b in CASES.values():
    assert abs(1000 * _f - (1000 - _s) * _b) < 20


@figure("t1-07-problem-two-brines", size=(FULL, H), kind="drawing",
        alt="Two tanks. Tank A: a feed of 1000 kg/h with 35 g/kg of salt, 100 kg/h of steam at the top, 900 kg/h of brine with 38.9 g/kg at the bottom. Tank B: a feed of 1000 kg/h with 70 g/kg, 500 kg/h of steam, 500 kg/h of brine with 140 g/kg. Below tank A a scale from 0 to 150 g/kg with three points at 0, 35 and 38.9. Below tank B the same scale without points.")
def way(c):
    page(c, FULL, H)
    for (name, (f, s, b)), x in zip(CASES.items(), (0.2, 7.0)):
        a = x + 2.35
        tank(c, a, 3.6, a + 1.6, 6.6, 0.4, r=0.3)
        words(c, a + 0.8, 5.65, name, size="large")
        arrow(c, [(x, 4.9), (a - 0.05, 4.9)], colour=MASS, width=1.5)
        words(c, x + 1.1, 5.3, "1000")
        words(c, x + 1.1, 4.45, f"{f} g/kg", colour=MASS)
        arrow(c, [(a + 0.8, 6.6), (a + 0.8, 7.3), (a + 2.1, 7.3)], kind="gone")
        words(c, a + 2.2, 7.3, f"steam {s}", pos="right", colour=GREY)
        arrow(c, [(a + 1.6, 4.1), (a + 3.7, 4.1)], colour=MASS, width=1.5)
        words(c, a + 2.6, 4.5, f"{1000 - s}")
        words(c, a + 2.6, 3.65, f"{b:g} g/kg", colour=MASS)
        # the scale
        y, w = 1.6, 5.4
        c.segment((x + 0.3, y), (x + 0.3 + w, y), width=1.1)
        for k in range(0, 151, 10):
            u = x + 0.3 + w * k / 150
            c.segment((u, y), (u, y - (0.18 if k % 50 == 0 else 0.1)), width=0.9)
            if k % 50 == 0:
                words(c, u, y - 0.48, str(k), colour="mutedtext")
        words(c, x + 0.3 + w / 2, 0.45, f"salt in tank {name}, g/kg", colour="mutedtext")
        if name == "A":
            for v in (0, f, b):
                dot(c, (x + 0.3 + w * v / 150, y), "ink", 0.1)
