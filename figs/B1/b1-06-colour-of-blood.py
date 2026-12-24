"""B1, Chapter 6, fig:hbn-colour. The molar absorption of haemoglobin with and without oxygen (data/B1/blood-colour, Prahl)."""

import csv
import math
from pathlib import Path

from _b1 import page
from _b1_06 import BRIGHT, DARK, words
from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as ph

H = 2.7
with open(Path(__file__).resolve().parents[2] / "data/B1/blood-colour/extract/coefficients.csv", encoding="utf-8") as _f:
    ROWS = [tuple(map(float, r)) for r in list(csv.reader(_f))[1:]]
AT = {r[0]: r[1:] for r in ROWS}
assert 9.5 < AT[660][1] / AT[660][0] < 10.5


@figure("b1-06-colour-of-blood", size=(FULL, H), kind="spectrum",
        alt="A graph of the absorption of haemoglobin against the wavelength from 450 to 750 nanometres, with powers of ten on the left. The curve with oxygen has two peaks in the green and then falls steeply. The curve without oxygen has one peak in the green and falls slowly. At 660 nanometres an arrow marks a factor of ten between them.")
def f(c):
    page(c, FULL, H)
    f = ph.Frame(c, (450, 750), (2, 5.2), box=(2.0, 1.0, 11.6, 5.7))
    f.axes(r"\lambda", "", "nm", "", xticks=range(450, 751, 50), yticks=(2, 3, 4, 5), yticklabels=("10^2", "10^3", "10^4", "10^5"))
    for a, b, tone, name in ((500, 565, "#E3F3E1", "green"), (620, 750, "#FBE6E3", "red")):
        c.polygon([f(a, 2), f(b, 2), f(b, 5.2), f(a, 5.2)], fill=tone, color=None, layer=FILL)
        words(c, (f((a + b) / 2, 5.2)[0], f(0, 5.2)[1]), name, "below", "ink")
    c.path(f.pts([r[0] for r in ROWS], [math.log10(r[1]) for r in ROWS]), color=BRIGHT, width=1.6)
    c.path(f.pts([r[0] for r in ROWS], [math.log10(r[2]) for r in ROWS]), color=DARK, width=1.6)
    a, b = (math.log10(v) for v in AT[660])
    c.arrow(f(660, a + 0.05), f(660, b - 0.05), color="ink", width=0.9, both=True)
    words(c, f(660, (a + b) / 2 + 0.05), "ten times", "right", "ink")
    words(c, f(700, 2.3), "with oxygen, bright", "center", BRIGHT)
    words(c, f(694, 3.86), "without oxygen, dark", "center", DARK)
    words(c, (2.15, 5.98), "absorption in L/(mol cm)", "right", "ink")
