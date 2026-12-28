"""M3, Chapter 4, section 5. The twenty strengths of 1921 against the thickness of the glass."""

# names
import math

from _m3 import CERAMIC, METAL, dot, line, page, powers, says, words
from _m3_04 import program

from chb.figlib import FULL, figure
# end

H = 3.4


@figure("m3-04-griffiths-fibres", size=(FULL, H), aspect="auto", kind="graph",
        alt="Twenty measured points on axes with powers of ten: the strength of glass in megapascals against its thickness in micrometres. The thick rod of 1016 micrometres stands at 172 megapascals. The points climb to the left along a nearly straight line, over 610 at 47 micrometres, 1130 at 18, 2290 at 6.6, up to 3390 at 3.3 micrometres. A dashed line at 486 megapascals marks the strongest steel bar of the class.")
def fibres(c):
    page(c, FULL, H)
    pts = program("griffith-fibres").fibres()
    at = powers(c, (1.9, 1.5, 12.6, 7.2), (2, 2000), (100, 5000), ((0.30103, "2"), (1, "10"), (2, "100"), (3, "1,000")), ((2, "100"), (3, "1,000")), "thickness of the glass in µm", "strength in MPa")
    for s in (200, 500, 2000, 5000):
        words(c, 1.8, at(2, s)[1], f"{s:,}", pos="left", gap=1.5)
    n = len(pts)
    lx, ly = [math.log10(d) for d, _ in pts], [math.log10(s) for _, s in pts]
    mx, my = sum(lx) / n, sum(ly) / n
    slope = sum((u - mx) * (v - my) for u, v in zip(lx, ly)) / sum((u - mx) ** 2 for u in lx)
    c.path([at(d, 10 ** (my + slope * (math.log10(d) - mx))) for d in (2.4, 1016)], color=CERAMIC, width=1.2, dash="dashed")
    c.segment(at(2, 486), at(2000, 486), color=METAL, width=1.2)
    words(c, *at(330, 570), "the strongest steel bar", pos="right", colour=METAL)
    for d, s in pts:
        dot(c, *at(d, s), colour=CERAMIC, r=0.09)
    words(c, *at(900, 230), ["the rod of", "one millimetre"], line=0.4)
    words(c, *at(5.0, 3900), "the thinnest thread, 3.3 µm", pos="right")
    words(c, *at(60, 1300), f"our line has the slope $-0.59$", pos="right", colour=CERAMIC)
    hair = at(70, 100)[0]
    c.path([(hair, 2.0), (hair, 1.55)], arrow="->", color="mutedtext", width=1.0)
    words(c, hair, 2.2, "about a hair", colour="mutedtext")
    says(c, 13.35, 0.22, "measured by Griffith, 1921; the line is ours")
