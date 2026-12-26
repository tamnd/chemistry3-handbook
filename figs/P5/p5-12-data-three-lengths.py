"""P5, Chapter 12, fig:ftr-data-lengths. The table spectra.csv as curves."""

import csv
import os

from _p5_10 import FULL, INK, ROOT, SHAKE, Graph, W, figure, page, say, says
from _p5_12 import ALL, absorbance, cut, light, signal

H = 2.9
with open(os.path.join(ROOT, "hcl-raw-signal", "extract", "spectra.csv"), encoding="utf-8") as _f:
    ROWS = list(csv.DictReader(_f))
SETS = (("all", 1, INK, "all, 4.15 cm", 330), ("quarter", 4, SHAKE, "a quarter, 1.04 cm", 205), ("eighth", 8, "#1D4ED8", "an eighth, 0.52 cm", 150))


@figure("p5-12-data-three-lengths", size=(FULL, H), kind="spectrum",
        alt="Three curves from 2922.8 to 2927 with dots on them. With all readings there are two thin lines, with the heights 0.42 and 0.15. With a quarter there are two low hills with a valley between them. With an eighth there is one flat hill.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.2, 1.1, W - 0.35, 6.5), (2922.7, 2927.1), (0, 430))
    g.frame((0, 100, 200, 300, 400), [(v, str(v)) for v in range(2923, 2928)])
    gas, empty = signal(light(True)), signal(light(False))
    for name, part, ink, words, y in SETS:
        nu, a = absorbance(ALL // part, zeros=8 if part == 1 else 32, with_gas=gas, empty=empty)
        p = cut(nu, 1000 * a, 2922.72, 2927.08)
        g.line(p, ink, 1.4)
        for r in ROWS:
            g.dot(float(r["wavenumber"]), int(r[name]), 0.08, ink)
        x = 2926.13
        say(c, g.x(x) + 0.1, g.y(y) + 0.15, words, pos="right", color=ink)
    g.names("wavenumber, cm⁻¹", "absorbance in thousandths")
    says(c, 5.5, 0.32, "computed")
