"""E1, Chapter 3, fig:tee-spit. Fluoride in saliva before brushing and in three stretches of time after it."""

from _e1 import tint
from _e1_03 import FLUORIDE, STRUT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SEEN = ((0, 15, 7.34, "7.34"), (60, 75, 0.61, "0.61"), (120, 135, 0.15, "0.15"))
assert 7.34 / 0.13 > 50 and 0.61 < 0.1 * 7.34


@figure("e1-03-spit-do-not-rinse", size=(FULL, 2.35), kind="graph",
        alt="Bars of fluoride in saliva against time. Before brushing 0.13 milligrams in a litre. In the first quarter of an hour 7.34, after one hour 0.61, after two hours 0.15.")
def spit(c):
    f = ph.Frame(c, (-30, 150), (0, 8), box=(0, 0, 12.2, 4.4))
    f.axes(None, None, xticks=[0, 30, 60, 90, 120, 150], yticks=[0, 2, 4, 6, 8])
    for a, b, v, words in ((-23, -8, 0.13, "before: 0.13"), *SEEN):
        c.path([f(a, 0), f(b, 0), f(b, v), f(a, v)], closed=True, color=FLUORIDE if a >= 0 else "#6B7280", width=0.9, fill=tint(FLUORIDE if a >= 0 else "#6B7280", 0.45))
        c.text(f((a + b) / 2, v) if a < 10 and v < 7 or a > 10 else f(b, v - 0.45), STRUT + words, pos="above" if v < 7 else "right", gap=4)
    c.path([f(0, 0), f(0, 8)], color="ink", width=0.8, dash="dotted")
    c.text((0.1, 4.8), STRUT + "fluoride in the saliva, mg/L", pos="right", gap=0)
    c.text((6.1, -0.95), STRUT + "minutes after brushing")
    c.view(-0.95, 12.5, -1.2, 5.05)
