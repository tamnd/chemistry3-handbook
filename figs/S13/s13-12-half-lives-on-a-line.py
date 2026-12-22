"""S13, Chapter 12, fig:dec-half-lives-on-a-line. Twelve half-lives on a scale where each mark is a factor of 100."""

import math

from _s13 import page
from _s13_12 import HALF, LIVE, YEAR, tint

from chb.figlib import FULL, figure

SHOW = "Og-294", "Cn-282", "Fl-286", "Rn-220", "F-18", "Rn-222", "I-131", "H-3", "Ra-226", "C-14", "U-235", "U-238"
NAME = {"Og": "oganesson", "Cn": "copernicium", "Fl": "flerovium", "Rn": "radon", "F": "fluorine", "I": "iodine", "H": "hydrogen", "Ra": "radium", "C": "carbon", "U": "uranium"}
AT = {"Og-294": 1, "Cn-282": -1, "Fl-286": 1, "Rn-220": 1, "F-18": 1, "Rn-222": -1, "I-131": 1, "H-3": -1, "Ra-226": 1, "C-14": -1, "U-235": 1, "U-238": -1}
LO, HI = -4, 18
MARKS = {-4: "0.1 ms", -2: "10 ms", 0: "1 s", 2: "100 s", 4: "3 h", 6: "12 d", 8: "3 y", 10: "300 y", 12: "30 000 y", 14: "", 16: "300 million y", 18: ""}
assert abs(1e4 / 3600 - 2.8) < 0.05 and abs(1e6 / 86400 - 11.6) < 0.05 and abs(1e8 / YEAR - 3.2) < 0.05 and abs(1e16 / YEAR / 1e6 - 317) < 1


@figure("s13-12-half-lives-on-a-line", size=(FULL, 2.05), kind="graph",
        alt="A line of time from one ten-thousandth of a second to billions of years, where each mark is a hundred times the one "
            "before. On it stand twelve isotopes: oganesson-294 and copernicium-282 under a thousandth of a second, flerovium-286 "
            "under a second, radon-220 near a minute, fluorine-18 at two hours, radon-222 and iodine-131 at days, hydrogen-3 at 12 "
            "years, radium-226 and carbon-14 at thousands of years, uranium-235 and uranium-238 near a billion years.")
def line(c):
    page(c, FULL, 2.05)
    y = 3.0

    def x(e):
        return 0.7 + 12.0 * (e - LO) / (HI - LO)

    c.arrow((x(LO), y), (x(HI) + 0.4, y), color="ink", width=1.0)
    for e, words in MARKS.items():
        c.segment((x(e), y - 0.13), (x(e), y + 0.13), color="ink", width=0.8)
        if words:
            c.text((x(e), 0.95), words, size="footnotesize")
            c.segment((x(e), 1.25), (x(e), y - 0.13), color="light", width=0.5)
    c.text((x(7), 0.35), "Half-life")
    for k in SHOW:
        p = x(math.log10(HALF[k]))
        c.point((p, y), color=LIVE, r=2.6)
        s, a = k.split("-")
        up = AT[k]
        c.segment((p, y + 0.1 * up), (p + 0.35, y + 0.5 * up), color=LIVE, width=0.6)
        c.label((p + 0.35, y + 0.55 * up), rf"{{}}^{{{a}}}\mathrm{{{s}}}", pos="above right" if up > 0 else "below right", size="footnotesize")
