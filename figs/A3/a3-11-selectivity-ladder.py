"""A3, Chapter 11: selectivity ladder."""

from _a3_11 import ANALYTE, DISTURB, INK, Graph, ion, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-selectivity-ladder", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Ten bars on a scale of powers of ten, from ten to the minus 11 up to a million. From the top: chloride with iodide a "
            "million, sodium with hydrogen a thousand, chloride with bromide a hundred, fluoride with hydroxide a tenth, potassium "
            "with sodium 0.05, calcium with magnesium 0.032, chloride with hydroxide 0.01, nitrate with chloride 0.006, iodide with "
            "chloride a millionth, hydrogen with sodium ten to the minus 11. A line at 1 divides them.")
def selectivity_ladder(c):
    page(c, FULL, 3.4)
    data = (("chloride", "iodide", 1e6), ("sodium", "hydrogen", 1e3), ("chloride", "bromide", 100), ("fluoride", "hydroxide", 0.1), ("potassium", "sodium", 0.05), ("calcium", "magnesium", 0.032),
            ("chloride", "hydroxide", 0.01), ("nitrate", "chloride", 0.006), ("iodide", "chloride", 1e-6), ("hydrogen", "sodium", 1e-11))
    g = Graph(c, (1e-12, 1e7), (0, 10), (4.9, 1.2, 8.2, 6.3), [(10.0**k, f"$10^{{{k}}}$" if k else "1") for k in (-12, -9, -6, -3, 0, 3, 6)], [], "selectivity coefficient", "", logx=True)
    words(c, 2.35, 8.05, "electrode for", pos="left")
    words(c, 2.6, 8.05, "rival", pos="right")
    for k, (a, b, v) in enumerate(data):
        y = 7.2 - 0.62 * k
        ink = DISTURB if v > 1 else ANALYTE
        words(c, 2.35, y, a, pos="left")
        words(c, 2.6, y, b, ink, "right")
        x0, x1 = sorted((g(1, 0)[0], g(v, 0)[0]))
        c.polygon([(x0, y - 0.16), (x1, y - 0.16), (x1, y + 0.16), (x0, y + 0.16)], fill=tint(ink, 0.6), color=ink, width=0.9)
    x = g(1, 0)[0]
    c.segment((x, 1.2), (x, 7.6), color=INK, width=1.6)
    words(c, x + 0.2, 8.05, "the rival wins", DISTURB, "right")
    words(c, x - 0.2, 8.05, "its own ion wins", ANALYTE, "left")
