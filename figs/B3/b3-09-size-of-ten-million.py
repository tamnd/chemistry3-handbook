"""B3, Chapter 9, fig:rbs-size-of-ten-million. Factors of a rate and heights of a hill on two scales side by side, at 25 °C."""

import math

from _b3 import EDGE, page, tint
from _b3_01 import words
from _b3_09 import LARGE
from chb.figlib import FULL, figure

RT = 8.314e-3 * 298.15


@figure("b3-09-size-of-ten-million", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Two scales one above the other. The upper one shows how many times faster a step is, from 1 to a thousand million. The lower one shows how much lower the hill is, from 0 to 51 kilojoules per mole. Three marks: a factor of 10 is 5.7, a factor of 127 is 12, and the ribosome with 20 million is 41.7.")
def size(c):
    page(c, FULL, 2.0)
    x, w, y = 0.9, 11.6, 2.5
    def at(factor):
        return x + w * math.log10(factor) / 9
    c.segment((x, y + 0.62), (x + w, y + 0.62), color=EDGE, width=1.2)
    c.segment((x, y - 0.62), (x + w, y - 0.62), color=EDGE, width=1.2)
    for k in range(10):
        u = at(10**k)
        c.segment((u, y + 0.62), (u, y + 0.76), color=EDGE, width=0.9)
        words(c, u, y + 1.05, "1" if k == 0 else f"$10^{k}$")
    for e in range(0, 51, 10):
        u = at(math.exp(e / RT))
        c.segment((u, y - 0.62), (u, y - 0.76), color=EDGE, width=0.9)
        words(c, u, y - 1.05, str(e))
    words(c, x - 0.6, y + 1.75, "how many times faster", "right")
    words(c, x - 0.6, y - 1.75, "how much lower the hill is (kJ/mol)", "right")
    for factor, ink, name in ((10, "#0F6868", "10 times"), (math.exp(12 / RT), "#C2410C", "12 kJ/mol"), (2e7, LARGE, "the ribosome")):
        u = at(factor)
        c.segment((u, y - 0.62), (u, y + 0.62), color=ink, width=2.4)
        words(c, u + 0.12, y, name, "right", ink)
    _ = tint
