"""M3, Chapter 11, Section 11.4. Atoms that fly in straight lines leave a shadow behind a step."""

# names
import math

from _m3 import PULL, page, says, words

from chb.figlib import FILL, FULL, MARK, figure
# end

H = 2.4


@figure("m3-11-landing-in-a-line", size=(FULL, H), kind="drawing",
        alt="Small round atoms fly in slanted parallel lines from the upper left onto a step. The film is thick on the upper level and on the lower level far from the step, thin on the wall that faces the source, and behind the step a strip of the ground is bare.")
def draw(c):
    page(c, FULL, H)
    low, high, a, b, d = 1.5, 3.3, 4.2, 7.2, 0.16              # the ground, the top of the step, its two walls, the width of an atom
    c.path([(0.4, 1.0), (0.4, low), (a, low), (a, high), (b, high), (b, low), (13.0, low), (13.0, 1.0)], closed=True, color="#4A566A", width=1.3, fill="#C9D0DA", layer=FILL)
    slope = 1.05                                              # how far down an atom goes for each step to the right
    shade = b + (high + 3 * d - low) / slope                 # where the shadow of the step ends


    def film(x0, x1, y, rows):
        for j in range(rows):
            n = round((x1 - x0) / d)
            for i in range(n):
                c.circle((x0 + d * (i + 0.5), y + d * (0.5 + 0.93 * j)), 0.076, fill="#EAC899", color="#8A5A2B", width=0.5)


    film(0.45, a - d, low, 3)
    film(a, b, high, 3)
    film(shade, 12.95, low, 3)
    for j in range(11):
        c.circle((a - 0.5 * d, low + d * (0.5 + 1.0 * j)), 0.076, fill="#EAC899", color="#8A5A2B", width=0.5)
    for x in (0.6, 2.2, 5.0, 8.6, 10.2, 11.8):
        ground = high if a <= x <= b else low
        y0 = 5.4
        down = 0.95
        c.circle((x - 0.95, 5.3), 0.076, fill="#EAC899", color="#8A5A2B", width=0.5) if x > 1 else None
        if x > 1:
            c.path([(x - 0.95 + 0.08, 5.3 - 0.08 * slope), (x, 5.3 - 0.95 * slope)], arrow="->", color=PULL, width=1.4)
    c.segment((b, high + 3 * d), (shade, low), color="#94A3B8", width=1.0, dash="dashed", layer=MARK)
    words(c, 5.7, 2.5, "step")
    words(c, 5.7, 1.24, "ground")
    words(c, 2.0, 2.6, ["thin on", "the wall"])
    c.path([(2.75, 2.6), (a - d - 0.06, 2.6)], arrow="->", width=0.8)
    words(c, 9.0, 2.75, "the shadow stays bare", pos="right")
    c.path([(8.95, 2.65), (b + 0.8, low + 0.08)], arrow="->", width=0.8)
    says(c, 13.35, 0.4, "model, each atom stays where it lands")
