"""M3, Chapter 2, The opening. Steel in three views."""

# names
import math

from _m3 import page, says, words
from _m3_02 import iron, spoon
from _micro import BORDER, SHADES, cells, clip, starts

from chb.figlib import FULL, figure
# end

H = 2.5


@figure("m3-02-three-views-steel", size=(FULL, H), kind="three-views", aspect="auto",
        alt="Three pictures side by side. A steel spoon, a round field of a microscope with grains and their borders, and a cube of iron with an atom at each corner and one in the middle.")
def draw(c):
    page(c, FULL, H)
    s = 13.46 / 3
    for k, head in enumerate(("What you see", "What the particles do", "What you write")):
        words(c, s * (k + 0.5), 5.95, head)
    for k in (1, 2):
        c.segment((s * k, 0.7), (s * k, 5.7), color="light", width=0.8)
    spoon(c, 0.35, 3.6, 3.8)
    words(c, 0.5 * s, 1.35, ["a spoon,", "10 cm long"])
    for i, p in enumerate(cells(starts(34, 3.4, 3.4, seed=5), 3.4, 3.4)):
        for j in range(48):
            a = 2 * math.pi * j / 48
            p = clip(p, math.cos(a), math.sin(a), 1.65 + 1.7 * (math.cos(a) + math.sin(a))) if p else p
        if p:
            c.path([(1.5 * s - 1.7 + x, 2.05 + y) for x, y in p], closed=True, color=BORDER, width=1.0, fill=SHADES[i % 7])
    c.circle((1.5 * s, 3.75), 1.65, color="ink", width=1.4)
    words(c, 1.5 * s, 1.35, ["grains with borders,", "a field 0.3 mm wide"])
    iron(c, 2.5 * s, 3.75, 2.1)
    words(c, 2.5 * s, 1.35, ["the cube of iron,", "edge 0.287 nm, 2 atoms"])
    says(c, 13.35, 0.3, "drawn, the grains by a program")
