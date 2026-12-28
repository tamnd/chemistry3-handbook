"""M3, Chapter 4, section 2. One bar at five moments of its test, and the places on its curve."""

# names
import math

from _m3 import CRACK, dot, line, page, plot, says, words
from _m3_04 import bars, flat_bar, kind

from chb.figlib import BACK, FULL, figure
# end

H = 3.5


@figure("m3-04-build-the-curve", size=(FULL, H), aspect="auto", kind="graph",
        alt="Above a graph of stress against strain stand five pictures of one bar of steel 4130, joined to five points of the curve. a: before the pull. b: at 1 percent and 394 megapascals the bar looks the same. c: at 15 percent and 486 megapascals it is longer and thinner all over. d: at 30 percent and 452 megapascals it has a neck in the middle. e: at 36 percent it is in two.")
def build(c):
    page(c, FULL, H)
    p = bars()["steel-4130-2"]
    at = plot(c, (1.5, 1.6, 13.0, 4.7), (0, 40), (0, 500), (0, 10, 20, 30, 40), (0, 250, 500), "strain in percent", "stress in MPa")
    line(c, at, [(100 * e, s) for e, s in p])
    for name, e, neck, gap, x in (("a", 0.0, None, 0, 2.6), ("b", 0.01, None, 0, 4.3), ("c", 0.1466, None, 0, 6.3), ("d", 0.304, 0.88, 0, 10.2), ("e", 0.3637, 0.829, 0.1, 12.3)):
        q = min(p, key=lambda r: abs(r[0] - e))
        u, v = at(100 * q[0], q[1])
        w = 0.55 / math.sqrt(1 + min(e, 0.1466))
        y = 5.65
        flat_bar(c, x, y, y + 1.85 * (1 + e), w, neck=None if neck is None else (y + 0.92 * (1 + e), 0.55 * neck), gap=gap)
        c.segment((x, y - 0.12), (u, v), color="light", width=0.9, layer=BACK)
        dot(c, u, v, colour=CRACK)
        words(c, x - 0.45, y + 0.35, rf"\textbf{{{name}}}", pos="left")
    words(c, *at(19, 80), "read it from the left to the right: it is also the order in time", colour="mutedtext")
    says(c, 13.35, 0.2, "measured; the bars are drawn, with the measured length and the neck of the class")
