"""T6, Chapter 11, section 6. Beds of this chapter beside a person, at one scale."""

# names
from _t6 import LINE, TUBE, page, rect, says, soft, tint, words
from _t6_09 import CLAY
from _t6_11 import LIQUID, length, person, top

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("t6-11-family-at-one-scale", size=(FULL, H), kind="drawing",
        alt="Seven things on one ground line at one scale, about an eighth of a centimetre for a metre: the column of Cape Town of 0.30 metres, a person of 1.7 metres, the model tube for methane of 2.4 metres, our beds of 7.5, 22 and 43 metres for grains of 1, 3 and 6 millimetres, and a heap of ore 30 metres high.")
def way(c):
    page(c, FULL, H)
    k, y = 0.125, 1.75
    c.segment((0.3, y), (13.4, y), color=LINE, width=1.4)
    rect(c, 1.0 - 0.1 * k, y, 1.0 + 0.1 * k, y + 0.30 * k, colour=LIQUID, width=1.0, fill=LIQUID)
    c.arrow((1.0, y + 0.75), (1.0, y + 0.1), color=LIQUID, width=1.0)
    words(c, 1.0, y - 0.55, ["column of", "0.30 m"])
    person(c, 2.75, y, 1.7 * k)
    words(c, 2.75, y - 0.55, ["person", "1.7 m"])
    rect(c, 4.35, y, 4.40, y + 2.4 * k, colour=TUBE, width=1.0, fill=TUBE)
    words(c, 4.4, y - 0.55, ["tube of", "2.4 m"])
    for x, d in ((6.0, 1), (7.55, 3), (9.1, 6)):
        h = length(d)
        rect(c, x - 0.15, y, x + 0.15, y + h * k, colour=CLAY, width=1.2, fill=tint(CLAY, 0.45))
        words(c, x, y + h * k + 0.28, f"{h:.1f} m" if d == 1 else f"{h:.0f} m", colour=CLAY)
        words(c, x, y - 0.55, ["grains of", f"{d} mm"])
    top = 30 * k
    c.path(soft([(10.0, y), (10.7, y + 0.93 * top), (11.0, y + top), (12.3, y + top), (12.6, y + 0.93 * top), (13.3, y)]), closed=True, color=CLAY, width=1.2, fill=tint(CLAY, 0.7))
    words(c, 11.65, y + top + 0.28, "30 m", colour=CLAY)
    words(c, 11.65, y - 0.55, ["heap of ore,", "a high one"])
    says(c, 13.35, 0.3, "drawn to one scale, the widths of the beds are ours")
