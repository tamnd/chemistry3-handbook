"""O3, Chapter 5, fig:hid-brake-by-chloride. How much speed is left for four cations."""

from _o3 import GREY, STRUT
from _o3_05 import CATIONS, DASH, HALF, INKS, graph, left, page

from chb.figlib import FULL, figure


@figure("o3-05-brake-by-chloride", size=(FULL, 2.4), kind="graph",
        alt="Four falling curves against the chloride concentration from 0 to 0.10 mol per litre. The cation with two dihydrobenzofuran rings falls fastest. The one without a group stays near 100 percent.")
def views(c):
    page(c, FULL, 2.4)
    f = graph(c, (1.4, 1.4, 8.6, 5.0), (0, 0.10), (0, 100), r"$[\mathrm{Cl}^{-}]$, mol/L", "speed that is left, percent", (0, 0.02, 0.04, 0.06, 0.08, 0.10),
              (0, 25, 50, 75, 100), ["0", "0.02", "0.04", "0.06", "0.08", "0.10"])
    c.segment(tuple(f(0, 50)), tuple(f(0.10, 50)), color=GREY, width=0.8, dash="dashed")
    half = {"two dihydrobenzofuran": "0.0035", "two p-methoxy": "0.0076", "two p-methyl": "0.061", "diphenylmethyl": "2.1"}
    ys = {"two dihydrobenzofuran": 1.15, "two p-methoxy": 2.05, "two p-methyl": 2.95, "diphenylmethyl": 4.8}
    for (key, words), ink, dash in zip(CATIONS, INKS, DASH, strict=True):
        f.curve(lambda x, h=HALF[key]: 100 * left(x, h), 0, 0.10, color=ink, width=1.6, dash=dash)
        if HALF[key] < 0.1:
            c.circle(tuple(f(HALF[key], 50)), 0.075, fill="white", color=ink, width=1.0)
        y = ys[key]
        c.text((8.95, y + 0.21), STRUT + words, pos="right", gap=0, color=ink)
        c.text((8.95, y - 0.21), STRUT + f"half speed: {half[key]} mol/L", pos="right", gap=0, size="footnotesize", color="mutedtext")
