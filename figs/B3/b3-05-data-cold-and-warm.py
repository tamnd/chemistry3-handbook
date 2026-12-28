"""B3, Chapter 5, fig:dmg-data-cold-warm. The numbers of data/B3/cold-and-warm/extract/rates.csv."""

import csv
import math
from pathlib import Path

from _b3 import page
from _b3_01 import plot
from _b3_05 import HOT, words
from chb.figlib import FULL, figure

ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data" / "B3" / "cold-and-warm" / "extract" / "rates.csv").open(encoding="utf-8")))
RATE = {(r["what"], int(r["temperature_C"])): float(r["rate_per_second"]) for r in ROWS}


@figure("b3-05-data-cold-and-warm", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A falling straight line over 1000 divided by the temperature. Two filled points at 130 and 90 degrees Celsius lie on it on the left. On the right, at 25 degrees, the line ends a little under an open point.")
def data_cold_and_warm(c):
    page(c, FULL, 2.9)
    free = "free C in water"
    def x(t):
        return 1000 / (t + 273.15)
    def y(t):
        return math.log10(RATE[free, t])
    at = plot(c, 1.6, 1.1, 11.4, 5.6, (2.4, 3.5), (-11, -4), [2.4, 2.6, 2.8, 3.0, 3.2, 3.4], [-11, -10, -9, -8, -7, -6, -5, -4], "1000 K divided by the temperature", "rate constant in $\\mathrm{s^{-1}}$", ywords=[f"$10^{{{k}}}$" for k in range(-11, -3)])
    slope = (y(90) - y(130)) / (x(90) - x(130))
    def line(t):
        return y(90) + slope * (x(t) - x(90))
    if not 1.2e-10 < 10 ** line(25) < 1.4e-10:
        raise ValueError("the line does not end where the text says")
    c.path([at(x(130), y(130)), at(x(90), y(90))], color="#1D4ED8", width=2.2)
    c.path([at(x(90), y(90)), at(x(25), line(25))], color="#1D4ED8", width=2.2, dash="dashed")
    for t in (130, 90):
        p = at(x(t), y(t))
        c.circle(p, 0.13, fill="#1D4ED8", color="white", width=0.8)
        words(c, p[0] + 0.3, p[1] + 0.25, f"{t} °C", "right")
    p = at(x(25), y(25))
    c.circle(p, 0.13, fill="white", color=HOT, width=1.6)
    words(c, p[0] - 0.4, p[1] - 0.5, "25 °C, from the paper", colour=HOT)
