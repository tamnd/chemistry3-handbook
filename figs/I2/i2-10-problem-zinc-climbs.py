"""I2, Chapter 10, fig:stb-zinc-climbs, for @exr:stb-zinc-climbs. log K1 to log K4 of zinc(II) with ammonia (Bjerrum 1945), and what counting
four equal places gives, log((5-n)/n), moved to the same mean."""
import math

from _i2 import page
from _i2_10 import AMMONIA, Frame

from chb.figlib import FULL, figure

H = 2.5
ZINC, COUNT = "#92400E", "#64748B"


@figure("i2-10-problem-zinc-climbs", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two rows of four points. Zinc: 2.37, 2.44, 2.50 and 2.15, nearly level and with its top at the third. Counting: 2.97, 2.54, 2.19 and "
            "1.76, a steady fall.")
def zinc(c):
    page(c, FULL, H)
    logs = AMMONIA["Zn"]
    plain = [math.log10((5 - n) / n) for n in range(1, 5)]
    line = [v + sum(logs) / 4 - sum(plain) / 4 for v in plain]
    assert [round(v, 2) for v in line] == [2.97, 2.54, 2.19, 1.76], line
    f = Frame(c, 1.5, 1.0, 9.9, 5.5, (0.6, 4.4), (1.5, 3.1))
    f.axes([1, 2, 3, 4], [1.5, 2.0, 2.5, 3.0], xname="number of the ammonia that comes", yl=["1.5", "2.0", "2.5", "3.0"])
    c.label((1.5, 5.9), r"\log K_n", pos="right", gap=0)
    for row, hue, dash in ((line, COUNT, "dashed"), (logs, ZINC, "solid")):
        c.path([f.at(n + 1, v) for n, v in enumerate(row)], color=hue, width=1.6, dash=dash)
        for n, v in enumerate(row):
            c.circle(f.at(n + 1, v), 0.1, fill=hue, color="white", width=0.8)
    c.text(f.at(4.12, logs[3]), "zinc", pos="right", gap=0, color=ZINC)
    c.text(f.at(4.12, line[3]), "counting", pos="right", gap=0, color=COUNT)
