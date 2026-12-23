"""E1, Chapter 4, fig:sun-spectra. The absorbance of three filters against the wavelength, each with its own peak as 1, over the sunlight that arrives."""

import csv

from _e1_04 import AVO, BACK, OCR, OMC, lines, page, quad, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open("data/E1/uv-filters/extract/absorbance.csv", encoding="utf-8") as g:
    ROWS = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(g)]
with open("data/E1/sun-and-redness/extract/light.csv", encoding="utf-8") as g:
    SUN = [(int(r["wavelength_nm"]), float(r["ground_W_m2_nm"])) for r in csv.DictReader(g) if int(r["wavelength_nm"]) <= 400]
WAVE = next(k for k in ROWS[0] if "wave" in k)
CURVES = {n: [(r[WAVE], r[n] / max(q[n] for q in ROWS if q[WAVE] >= 280)) for r in ROWS if r[WAVE] >= 280] for n in ("avobenzone", "octocrylene", "octinoxate")}


@figure("e1-04-spectra-of-filters", size=(FULL, 2.6), kind="graph",
        alt="Absorbance from 280 to 400 nm for three filters, each drawn with its own peak as 1. Octinoxate and octocrylene take most near 305 nm and nearly nothing above 360 nm. Avobenzone takes "
            "most near 360 nm. A grey field shows that the sunlight on the ground begins near 300 nm and grows to the right.")
def spectra(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (280, 400), (0, 1.15), box=(1.1, 0.95, 9.8, 5.6))
    top = max(v for _, v in SUN)
    c.path([f(280, 0), *[f(w, 0.95 * v / top) for w, v in SUN], f(400, 0)], closed=True, color=None, fill="#ECEAE4", layer=BACK)
    f.axes("", "", xticks=(280, 300, 320, 340, 360, 380, 400), yticks=(0, 0.5, 1))
    say(c, 5.4, 0.25, "wavelength in nm")
    say(c, 0.4, 6.15, "absorbance, the peak of each filter is 1", pos="right")
    for n, colour, dash in (("octinoxate", OMC, "dashed"), ("octocrylene", OCR, "solid"), ("avobenzone", AVO, "solid")):
        c.path([f(*q) for q in CURVES[n]], color=colour, width=2.0, dash=dash)
    for y, n, colour, dash in ((5.2, "avobenzone", AVO, "solid"), (4.65, "octocrylene", OCR, "solid"), (4.1, "octinoxate", OMC, "dashed")):
        c.segment((10.1, y), (10.75, y), color=colour, width=2.0, dash=dash)
        say(c, 10.9, y, n, pos="right")
    quad(c, 10.1, 3.05, 10.75, 3.45, fill="#ECEAE4", colour="muted", width=0.4)
    lines(c, 10.9, 3.25, ("sunlight on", "the ground"), pos="right")
