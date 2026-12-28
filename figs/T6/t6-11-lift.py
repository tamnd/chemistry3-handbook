"""T6, Chapter 11, section 3. The loss of pressure of a metre of bed, up to the point where the gas carries the grains."""

# names
import math

from _t6 import REAL, TANK, TUBE, mark, page, plot, says, words
from _t6_09 import CLAY, same
from _t6_11 import LOOSE, lift, steep, weight

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-11-lift", size=(FULL, H), kind="graph",
        alt="The loss of pressure of a metre of bed against the speed of the gas, for grains of 0.1, 0.3 and 1 millimetre on an axis with powers of ten. Each line rises until it reaches 8.5 kilopascals, the weight of the grains, and then stays flat. The lines reach it at 7 millimetres, 6 centimetres and 44 centimetres in each second.")
def way(c):
    page(c, FULL, H)
    box = (1.6, 1.65, 12.4, 6.0)
    at0 = plot(c, box, (-3, 0.5), (0, 10), (-3, -2, -1, 0), (0, 2, 4, 6, 8, 10), "speed of the gas in m/s", "kPa for each metre", grid=True, tick=lambda k: {-3: "0.001", -2: "0.01", -1: "0.1", 0: "1"}[k])
    at = lambda u, v: at0(math.log10(u), v)                         # noqa: E731
    full = weight() / 1000
    for d, colour, t in ((0.1, TUBE, "0.1 mm"), (0.3, CLAY, "0.3 mm"), (1, TANK, "1 mm")):
        u = lift(d)
        pts = [0.001 * (u / 0.001) ** (i / 80) for i in range(81)]
        c.path([at(v, steep(d, v, LOOSE) / 1000) for v in pts], color=colour, width=2.4)
        same(steep(d, u, LOOSE) / 1000, full, 6)
        mark(c, *at(u, full), colour=colour)
        x, y = at(u, full)
        words(c, x - 0.1, y + 0.33, {0.1: "7 mm/s", 0.3: "6 cm/s", 1: "44 cm/s"}[d], colour=colour)
        q = u * 0.55
        x, y = at(q, steep(d, q, LOOSE) / 1000)
        words(c, x - 0.12, y + 0.1, t, pos="left", colour=colour)
    c.segment(at(lift(0.1), full), at(10 ** 0.5, full), color=REAL, width=2.4)
    words(c, *at(1.75, 7.4), ["the grains", "float"], colour=REAL)
    says(c, 13.35, 0.35, "computed, grains of 1500 kg/m³ in air")
