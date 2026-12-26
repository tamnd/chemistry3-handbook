"""A3, Chapter 14: time and price."""

from _a3_14 import ANALYTE, METAL, Graph, model, page, words
from chb.figlib import FULL, figure


@figure("a3-14-time-and-price", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Samples in a day against the class of price from one to five. In class one stand the scale, the electrode and the thin "
            "layer, in class two coloured light and glow, in class three flame, infrared light, liquid column, gas column and two "
            "pans, in class four plasma, X-ray fluorescence and Raman light, and in class five the mass spectrometer. Open circles "
            "need a person all the time, full circles work on their own.")
def time_and_price(c):
    page(c, FULL, 2.75)
    g = Graph(c, (0.92, 6.05), (5, 500), (1.3, 1.25, 11.95, 4.7), [(k + 0.42, str(k)) for k in range(1, 6)], [5, 10, 50, 100, 500], "class of price, each about ten times dearer", "samples in a day", logy=True)
    for k in range(2, 6):
        c.segment(g(k - 0.05, 5), g(k - 0.05, 500), color=METAL, width=0.5, dash="dotted")
    for k, n, t, alone in ((1, 200, "scale", 0), (1, 80, "electrode", 0), (1, 12, "thin layer", 0), (2, 60, "coloured light", 0), (2, 35, "glow", 0), (3, 130, "flame", 0), (3, 75, "infrared", 0), (3, 30, "liquid col.", 1),
                           (3, 16, "gas column", 1), (3, 8, "two pans", 0), (4, 300, "plasma", 1), (4, 90, "X-ray fluor.", 0), (4, 45, "Raman", 0), (5, 40, "mass spec.", 1)):
        x, y = g(k + 0.06, n)
        c.circle((x, y), 0.11, fill=ANALYTE if alone else "white", color=ANALYTE, width=1.3, layer=3)
        words(c, x + 0.2, y, t, pos="right")
    c.circle((4.6, 6.6), 0.11, fill="white", color=ANALYTE, width=1.3)
    words(c, 4.8, 6.6, "a person stands beside it", pos="right")
    c.circle((9.2, 6.6), 0.11, fill=ANALYTE, color=ANALYTE, width=1.3)
    words(c, 9.4, 6.6, "works on its own", pos="right")
    model(c, 13.3, 0.45)
