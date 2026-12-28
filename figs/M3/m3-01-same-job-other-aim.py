"""M3, Chapter 1, Section 2. One function, two aims, two metals."""

# names
import math

from _m3 import LINE, page, rect, says, words
from _m3_01 import slab

from chb.figlib import FILL, FULL, MAIN, figure, tint
# end

H = 2.6


@figure("m3-01-same-job-other-aim", size=(FULL, H), kind="drawing",
        alt="Two frames of the same size. The one of aluminium alloy weighs 13.5 grams and gets a dent of 1.0 cubic millimetre from a knock of 0.24 joules. The one of titanium alloy weighs 22 grams and gets a dent of 0.27 cubic millimetres.")
def draw(c):
    page(c, FULL, H)
    for x0, head, name, mass, dent, size, colour in ((0.3, "aim: as light as possible", "aluminium alloy 6061-T6", 13.5, "1.0 mm³", 1.0, "#9CA3AF"),
                                                     (7.1, "aim: as small a dent as possible", "titanium alloy Ti-6Al-4V", 22.15, "0.27 mm³", 0.274, "#64748B")):
        m = x0 + 3.1
        words(c, m, 6.2, rf"\textbf{{{head}}}")
        words(c, m, 5.75, name, colour="mutedtext")
        c.path([(x0 + 0.1 + x, 3.0 + y) for x, y in slab(3.6, 2.3, 0.35)], closed=True, color=LINE, width=1.1, fill=colour, layer=FILL)
        c.path([(x0 + 0.35 + x, 3.25 + y) for x, y in slab(3.1, 1.8, 0.2)], closed=True, color=LINE, width=0.9, fill="#ffffff", layer=FILL)
        r = 0.36 * math.sqrt(size)
        c.circle((x0 + 3.62, 3.08), r, fill="#ffffff", color=None, width=0, layer=MAIN)
        c.arc((x0 + 3.62, 3.08), r, 60, 215, color="#B91C1C", width=1.5)
        words(c, x0 + 5.1, 3.15, ["dent", dent], colour="#B91C1C")
        words(c, x0 + 5.1, 4.55, ["mass", rf"{mass:.1f} g" if mass < 20 else "22 g"])
        w = 5.6 * mass / 22.15
        rect(c, x0 + 0.1, 1.75, x0 + 0.1 + w, 2.1, colour=LINE, width=0.7, fill=colour)
        w = 5.6 * size
        rect(c, x0 + 0.1, 1.2, x0 + 0.1 + w, 1.55, colour="#B91C1C", width=0.7, fill=tint("#B91C1C", 0.75))
    c.segment((6.75, 1.1), (6.75, 6.3), color="light", width=0.8)
    words(c, 0.3, 0.72, "upper bars the mass, lower bars the dent of the same knock of 0.24 J", pos="right", gap=0, colour="mutedtext")
    says(c, 13.35, 0.25, "computed from density and yield strength")
