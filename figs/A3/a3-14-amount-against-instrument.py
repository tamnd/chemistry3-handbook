"""A3, Chapter 14: amount against instrument."""

from _a3_14 import ANALYTE, GREY, METAL, Graph, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-amount-against-instrument", size=(FULL, 3.05), aspect="auto", kind="graph",
        alt="Twelve bars over an axis from a whole at the left to a billionth at the right. The two pans, the scale, X-ray "
            "fluorescence and infrared light stand at the left. The hot tube, the plasma and the mass spectrometer reach the right "
            "end. Four dots stand on the bars of flame, hot tube, plasma and liquid column.")
def amount_against_instrument(c):
    page(c, FULL, 3.05)
    g = Graph(c, (1, 1e-10), (0, 12), (3.6, 1.25, 9.5, 5.55), [(10.0 ** -k, t) for k, t in ((0, "1"), (3, "$10^{-3}$"), (6, "$10^{-6}$"), (9, "$10^{-9}$"))], [], "share of the sample that is the wanted substance", "", logx=True)
    bars = (("two pans", 0, 3, None), ("scale", 0, 4, None), ("infrared light", 0, 3, None), ("X-ray fluorescence", 0, 5.3, None), ("electrode", 1, 7, None), ("coloured light", 3, 7.3, None),
            ("flame", 3.5, 7, 1.5e-6), ("liquid column", 2, 7.3, 0.13e-6), ("glow", 4, 9, None), ("plasma", 3, 8.6, 5.4e-9), ("hot tube", 6, 9.2, 0.012e-6), ("mass spectrometer", 4, 10, None))
    for k, (t, a, b, dot) in enumerate(bars):
        (x0, y), x1 = g(10.0 ** -a, 11.5 - k), g(10.0 ** -b, 0)[0]
        c.polygon([(x0, y - 0.11), (x1, y - 0.11), (x1, y + 0.11), (x0, y + 0.11)], fill=tint(GREY, 0.55), color=None)
        words(c, 3.4, y, t, pos="left")
        if dot:
            c.circle((g(dot, 0)[0], y), 0.13, fill=ANALYTE, color="white", width=0.6, layer=4)
    for v in (1e-3, 1e-6, 1e-9):
        c.segment(g(v, 0), g(v, 12), color=METAL, width=0.5, dash="dotted")
    words(c, 3.6, 7.2, "a whole", pos="right")
    words(c, g(1e-3, 0)[0], 7.2, "a thousandth")
    words(c, g(1e-6, 0)[0], 7.2, "a millionth")
    words(c, g(1e-9, 0)[0], 7.2, "a billionth")
