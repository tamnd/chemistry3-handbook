"""M3, Chapter 12, section 2. Five real pairs between their two limits."""

# names
import math

from _m3 import dot, page, says, words
from _m3_12 import CARBON, FIBRE, PROTEIN, limits

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 3.6
ROWS = (("glass threads,", r"60\%, one direction", 0.6, 68.2, 3.0, (40, 8), FIBRE), ("cloth of glass,", r"50\%", 0.5, 68.2, 3.0, (25,), FIBRE),
        ("carbon threads,", r"60\%, one direction", 0.6, 223.0, 3.0, (135, 10), CARBON), ("cloth of carbon,", r"50\%", 0.5, 223.0, 3.0, (70,), CARBON), ("bone,", r"40\% mineral", 0.4, 83.0, 0.3, (14,), PROTEIN))


@figure("m3-12-real-ones-between", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five level bars on an axis for the modulus with powers of ten, from the lower to the upper limit. Glass threads in one direction: from 7 to 42, dots at 8 and 40. Cloth of glass: from 5.7 to 36, dot at 25. Carbon threads in one direction: from 7.4 to 135, dots at 10 and 135. Cloth of carbon: from 5.9 to 113, dot at 70. Bone: from 0.5 to 33, dot at 14.")
def real(c):
    page(c, FULL, H)
    x0, x1 = 4.6, 12.9

    def at(v):
        return x0 + (x1 - x0) * (math.log10(v) - math.log10(0.3)) / (math.log10(300) - math.log10(0.3))

    for p, t in ((0, "1"), (1, "10"), (2, "100")):
        c.segment((at(10**p), 1.5), (at(10**p), 8.7), color="light", width=0.8, layer=BACK)
        words(c, at(10**p), 1.18, t)
    c.path([(x0, 1.5), (x1 + 0.3, 1.5)], arrow="->", width=1.0)
    words(c, (x0 + x1) / 2, 0.75, "modulus in GPa", colour="mutedtext")
    for k, (a, b, v, f, m, seen, colour) in enumerate(ROWS):
        y = 8.0 - 1.35 * k
        up, low = limits(v, f, m)
        c.rounded_rect(at(low), y - 0.2, at(up), y + 0.2, 0.08, color=colour, width=1.0, fill=tint(colour, 0.78), layer=FILL)
        words(c, 0.35, y, [a, b], pos="right", gap=0)
        for s in seen:
            dot(c, at(s), y, colour="ink", r=0.12)
            words(c, at(s), y + 0.48, f"{s}")
    says(c, 13.35, 0.22, "computed limits, measured dots")
