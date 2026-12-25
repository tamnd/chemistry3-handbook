"""A3, Chapter 10: caffeine breaks."""

from _a3_10 import ANALYTE, RECORD, Graph, page, words
from chb.figlib import FULL, figure


@figure("a3-10-caffeine-breaks", size=(FULL, 3.6), aspect="auto", kind="spectrum",
        alt="Three bar spectra of the ion of caffeine with its proton. At the soft push 195 is the tallest and 138 is small. At the "
            "middle push 138 is the tallest, 195 has 44 percent and 110 has 11 percent. At the strong push 195 is gone, 138 is the "
            "tallest and 110, 123, 83 and 69 are tall too.")
def caffeine_breaks(c):
    page(c, FULL, 3.6)
    for k, (e, t) in enumerate(((30, "soft push"), (60, "middle push"), (90, "strong push"))):
        g = Graph(c, (40, 210), (0, 1.15), (1.2, 1.3 + 2.55 * (2 - k), 11.9, 1.95), range(40, 201, 20) if k == 2 else [], [(0, "0"), (0.5, "50"), (1, "100")], "$m/z$" if k == 2 else "", "")
        words(c, 1.5, g(40, 1.02)[1], t, pos="right")
        words(c, 1.5, g(40, 0.8)[1], f"{e} percent", "mutedtext", "right")
        for m, h in RECORD[e]:
            x, y = g(m, h / 999)
            c.segment((x, g(m, 0)[1]), (x, y), color=ANALYTE, width=2.0)
            if h > 240 or (m, h) in ((138.0662, 41), (110.0712, 110)):
                words(c, x + (0.35 if 109 < m < 111 and e == 90 else 0), y + 0.2 if y < g(m, 1.05)[1] else y, f"{m:.0f}", ANALYTE)
