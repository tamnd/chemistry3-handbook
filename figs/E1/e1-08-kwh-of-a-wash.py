"""E1, Chapter 8, fig:lau-kwh. Energy to heat 10 L of water from 15 °C to four temperatures."""

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import FULL, figure

KWH = {t: 10 * 4.18 * (t - 15) / 3600 for t in (30, 40, 60, 90)}
assert [round(v, 2) for v in KWH.values()] == [0.17, 0.29, 0.52, 0.87] and abs(KWH[60] / KWH[30] - 3) < 1e-9


@figure("e1-08-kwh-of-a-wash", size=(FULL, 1.75), kind="graph",
        alt="Four bars: 0.17 kWh for 30 °C, 0.29 for 40 °C, 0.52 for 60 °C and 0.87 for 90 °C.")
def kwh(c):
    page(c, FULL, 1.75)
    for i, (t, v) in enumerate(KWH.items()):
        y = 3.85 - 1.05 * i
        c.text((1.4, y), STRUT + f"{t} °C", pos="left", gap=0)
        c.path([(1.6, y - 0.33), (1.6 + 11 * v, y - 0.33), (1.6 + 11 * v, y + 0.33), (1.6, y + 0.33)], closed=True, color="#B45309", width=0.9, fill=tint("#B45309", 0.65))
        c.text((1.75 + 11 * v, y), STRUT + f"{v:.2f} kWh", pos="right", gap=0)
