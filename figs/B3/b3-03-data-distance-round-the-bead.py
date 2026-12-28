"""B3, Chapter 3, fig:pkg-data. The distance of the phosphorus atoms of strand I from the axis of the bead, from data/B3/path-round-the-bead."""

import math

from _b3 import DNA, PHOSPHORUS, page
from _b3_01 import plot, words
from _b3_03 import path
from chb.figlib import FULL, figure


@figure("b3-03-data-distance-round-the-bead", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A wave of 146 dots. The distance from the axis goes up and down 14 times between about 3.0 and 5.5 nanometres as one follows the strand from atom minus 72 to 73. A flat line stands at 4.19 nanometres, the mean distance of the pairs. At both ends the dots rise higher.")
def distance(c):
    page(c, FULL, 2.8)
    threads, pairs, _ = path()
    one = [(int(n), math.hypot(x, y)) for s, n, x, y, _ in threads if s == "I"]
    mean = sum(math.hypot(x, y) for _, x, y, _ in pairs) / len(pairs)
    if round(mean, 2) != 4.19 or len(one) != 146:
        raise ValueError((mean, len(one)))
    top = math.ceil(max(r for _, r in one) * 2) / 2
    at = plot(c, 1.1, 1.05, 11.9, 5.2, (-75, 75), (2.5, top), list(range(-70, 71, 10)), [2.5 + 0.5 * k for k in range(round((top - 2.5) / 0.5) + 1)], "number of the phosphorus atom", "distance from the axis, nm",
              xwords=[f"{n}".replace("-", "−") for n in range(-70, 71, 10)])
    c.segment(at(-75, mean), at(75, mean), color=PHOSPHORUS, width=1.4)
    c.path([at(n, r) for n, r in one], color=DNA, width=0.7)
    for n, r in one:
        c.circle(at(n, r), 0.062, fill=DNA, color=None)
    words(c, at(0, 0)[0], at(0, 2.75)[1], f"flat line: the pairs, {mean:.2f} nm on average", colour=PHOSPHORUS)
