"""P1, Chapter 6, fig:orb-lab-three-rules. The wavelengths that the 16 readings of Table II of davisson1927 give, over the
voltage, with the rule of de Broglie and two others that go through the same first point."""

import csv
import math
from pathlib import Path

from _p1_06 import NEG, SHADE, wavelength

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

BEAMS = "data/P1/davisson-germer-1927/extract/surface-beams.csv"
ROWS = [(float(r["volts"]), (124 if r["azimuth"] == "110" else 215) * math.sin(math.radians(float(r["angle_deg"]))))
        for r in csv.DictReader(Path(BEAMS).read_text().splitlines())]
RATIO = sorted(w / (1226 / math.sqrt(v)) for v, w in ROWS)
assert len(ROWS) == 16 and f"{RATIO[0]:.2f}" == "0.94" and RATIO[1] > 0.97 and RATIO[-1] < 1.01
assert f"{sum(RATIO[1:]) / 15:.3f}" == "0.993"
V0, W0 = ROWS[0]


def rival(p):
    return lambda v: W0 * (V0 / v) ** p


assert round(rival(1)(112.5)) == 61 and round(rival(0.25)(112.5)) == 156


@figure("p1-06-lab-three-rules", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph of the wavelength in picometres over the voltage from 25 to 125 volts. Three curves fall from the same "
            "point at 32 volts and 214 picometres. The middle one is the rule of de Broglie. Eleven readings near 35 volts "
            "and five near 105 volts lie on it. At 112 volts one other curve is far below the readings, at 61 "
            "picometres, and the other is far above them, at 156 picometres.")
def three_rules(c):
    pl.plot_frame(c, 25, 128, 0, 260, x="", y="", xticks=(30, 50, 70, 90, 110), yticks=(0, 50, 100, 150, 200, 250))
    c.text((76, 0), "voltage in V", pos="below", gap=16, size="footnotesize")
    c.text((25, 276), "wavelength in pm", pos="right", gap=6, size="footnotesize")
    xs = [27 + 0.5 * i for i in range(182)]
    for p in (1, 0.25):
        c.path([(x, rival(p)(x)) for x in xs if rival(p)(x) < 250], color=SHADE, width=0.9, dash="dashed")
    c.path([(x, wavelength(x)) for x in xs if wavelength(x) < 250], color="ink", width=1.2)
    for v, w in ROWS:
        c.point((v, w), color=NEG, r=1.9)
    c.text((72, rival(1)(72)), "one over the voltage", pos="below left", gap=3, size="footnotesize")
    c.text((60, 212), "one over the fourth root", pos="right", gap=3, size="footnotesize")
    c.text((72, wavelength(72)), "de Broglie", pos="above", gap=3, size="footnotesize")
