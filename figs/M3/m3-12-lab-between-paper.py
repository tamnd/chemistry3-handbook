"""M3, Chapter 12, section 7. The empty sheet of the lab on paper, with the first bar."""

# names
import math

from _m3 import COMPOSITE, page, rect, says, words
from _m3_12 import limits

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 3.5


@figure("m3-12-lab-between-paper", size=(FULL, H), aspect="auto", kind="graph",
        alt="An empty sheet with the modulus on the upright axis, from 1 to 200 gigapascals with powers of ten. Six places lie side by side: K1, G1, A1, K2, G2 and A2. In the first one a bar goes from 7.35 to 135. The other five are empty.")
def sheet(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.6, 13.0, 1.55, 7.85
    at = lambda v: y0 + (y1 - y0) * math.log10(v) / math.log10(200)
    for v in (*range(1, 10), *range(10, 100, 10), 100, 200):
        big = v in (1, 2, 5, 10, 20, 50, 100, 200)
        c.segment((x0, at(v)), (x1, at(v)), color="light", width=1.0 if v in (1, 10, 100) else 0.5, layer=BACK)
        if big:
            words(c, x0 - 0.12, at(v), str(v), pos="left")
    c.segment((x0, y0), (x1, y0), width=1.0)
    c.segment((x0, y0), (x0, y1), width=1.0)
    words(c, x0 - 0.3, y1 + 0.5, "modulus in GPa", pos="right", colour="mutedtext")
    for i, t in enumerate(("K1", "G1", "A1", "K2", "G2", "A2")):
        x = x0 + (i + 0.5) * (x1 - x0) / 6
        c.segment((x, y0), (x, y1), color="light", width=0.6, layer=BACK)
        words(c, x, y0 - 0.38, rf"\textbf{{{t}}}")
        if i == 0:
            up, low = limits(0.6, 223)
            rect(c, x - 0.22, at(low), x + 0.22, at(up), colour=COMPOSITE, width=1.3, fill=tint(COMPOSITE, 0.7), layer=FILL)
            words(c, x + 0.35, at(up), "135", pos="right", colour=COMPOSITE)
            words(c, x + 0.35, at(low), "7.35", pos="right", colour=COMPOSITE)
    says(c, 13.35, 0.3, "computed: the bar for K1; the rest is yours")
