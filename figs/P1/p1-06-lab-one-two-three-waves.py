"""P1, Chapter 6, fig:orb-lab-one-two-three-waves. The extra way from row to row against the computed wavelength, for the 19
beams of Table I of davisson1927 that have an angle: they belong to one, two or three waves, and nearly all are a little low."""

import csv
import math
from pathlib import Path

from _p1_06 import NEG, SHADE

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

BEAMS = "data/P1/davisson-germer-1927/extract/deep-beams.csv"
ROWS = [(1226 / math.sqrt(float(r["volts"])),
         (124 if r["azimuth"] == "110" else 215) * math.sin(math.radians(float(r["angle_deg"]))))
        for r in csv.DictReader(Path(BEAMS).read_text().splitlines()) if "<" not in r["angle_deg"]]
WAVES = [w / l for l, w in ROWS]
ORDER = [round(q) for q in WAVES]
assert len(ROWS) == 19 and [ORDER.count(n) for n in (1, 2, 3)] == [10, 6, 3]
assert sum(q < n for q, n in zip(WAVES, ORDER)) == 18 and f"{min(q / n for q, n in zip(WAVES, ORDER)):.2f}" == "0.83"


@figure("p1-06-lab-one-two-three-waves", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph of the extra way from row to row in picometres over the computed wavelength from 50 to 180 picometres. "
            "Three straight lines are for one, two and three whole waves. Ten beams lie near the line for one wave, six near "
            "that for two and three near that for three. All but one of them are a little below their line.")
def one_two_three(c):
    pl.plot_frame(c, 50, 180, 0, 230, x="", y="",
                  xticks=(60, 80, 100, 120, 140, 160), yticks=(0, 50, 100, 150, 200))
    for n, end, name in ((1, 178, "one wave"), (2, 112, "two waves"), (3, 75, "three waves")):
        c.segment((52, 52 * n), (end, end * n), color=SHADE, width=0.9)
        c.text((end, end * n), name, pos="right" if n > 1 else "above left", gap=3, size="footnotesize")
    for l, w in ROWS:
        c.point((l, w), color=NEG, r=2.1)
    c.text((183, -30), "wavelength from the voltage, pm", pos="left", gap=0, size="footnotesize")
    c.text((52, 243), "extra way, pm", pos="right", gap=2, size="footnotesize")
