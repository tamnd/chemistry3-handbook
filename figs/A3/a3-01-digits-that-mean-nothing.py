"""A3, Chapter 1, fig:ins-digits. Three readings of one bottle: 0.2134, 0.2201 and 0.2087, their mean 0.214 and their spread 0.006."""

from _a3 import ANALYTE, STRUT, model, page
from _a3_01 import BODY
from chb.figlib import FULL, figure

READINGS = (0.2134, 0.2201, 0.2087)
MEAN = sum(READINGS) / 3
SPREAD = (sum((y - MEAN) ** 2 for y in READINGS) / 2) ** 0.5


@figure("a3-01-digits-that-mean-nothing", size=(FULL, 1.9), kind="drawing",
        alt="Left: three screens with 0.2134, 0.2201 and 0.2087. In each the digits 0.2 are dark and the other three are pale. Right: a line from 0.20 to 0.23 "
            "with three dots at these places, a mark at the mean 0.214 and a band of 0.006 on both sides.")
def digits(c):
    page(c, FULL, 1.9)
    for k, y in enumerate(READINGS):
        h = 3.75 - 1.05 * k
        c.rounded_rect(1.6, h - 0.4, 4.2, h + 0.4, 0.1, fill="#EEF4E8", color=BODY, width=1.3)
        s = f"{y:.4f}"
        for j, d in enumerate(s):
            c.text((2.2 + 0.28 * j - (0.05 if j > 1 else 0), h), STRUT + d, color="ink" if j < 3 else "#7B8794")
        c.text((1.3, h), STRUT + ("first", "second", "third")[k], pos="left", gap=0, color="mutedtext")
    x = lambda v: 6.1 + (v - 0.20) / 0.03 * 6.6          # noqa: E731
    y0 = 2.0
    c.polygon([(x(MEAN - SPREAD), y0), (x(MEAN + SPREAD), y0), (x(MEAN + SPREAD), y0 + 1.1), (x(MEAN - SPREAD), y0 + 1.1)], fill="#E3ECFB", color="#E3ECFB", width=0.2)
    c.segment((x(0.20), y0), (x(0.23), y0), color="ink", width=1.0)
    for v in (0.20, 0.21, 0.22, 0.23):
        c.segment((x(v), y0 - 0.1), (x(v), y0 + 0.1), color="ink", width=0.8)
        c.text((x(v), y0 - 0.4), f"{v:.2f}")
    for v in READINGS:
        c.circle((x(v), y0 + 0.35), 0.1, n=24, fill=ANALYTE, color=ANALYTE, width=0.5)
    c.segment((x(MEAN), y0), (x(MEAN), y0 + 1.1), color=ANALYTE, width=1.4)
    c.text((x(MEAN), y0 + 1.5), f"mean {MEAN:.3f}", color=ANALYTE)
    c.arrow((x(MEAN), y0 + 0.8), (x(MEAN + SPREAD), y0 + 0.8), color=ANALYTE, width=0.9, both=True)
    c.text((x(MEAN + SPREAD) + 0.1, y0 + 0.8), f"{SPREAD:.3f}", pos="right", gap=0, color=ANALYTE)
    c.text((x(0.215), 0.75), STRUT + "what an honest screen would say: 0.21")
    model(c, 13.3, 4.55)
