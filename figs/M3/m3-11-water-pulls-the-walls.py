"""M3, Chapter 11, Section 11.3. A pore that dries: the hollow surface of the water draws the walls together."""

# names
import math

from _m3 import PULL, arrow, page, says, words

from chb.figlib import FILL, FULL, figure
# end

H = 2.4


@figure("m3-11-water-pulls-the-walls", size=(FULL, H), kind="drawing",
        alt="Left, a wide pore between two walls with a slightly hollow surface of water and short arrows that point inwards. Right, a narrow pore with a strongly hollow surface and long arrows.")
def draw(c):
    page(c, FULL, H)
    for mid, half, pull, name, value in ((3.4, 1.1, 0.75, "20 nm wide", "14 MPa"), (10.0, 0.55, 1.5, "10 nm wide", "29 MPa")):
        top, foot, level = 4.9, 1.35, 4.0
        for sign in (-1, 1):
            a, b = mid + sign * half, mid + sign * (half + 1.75)
            c.path([(a, foot), (b, foot), (b, top), (a, top)], closed=True, color="#8A5A2B", width=1.3, fill="#F3DBBB")
        arc = [(mid - half * math.cos(math.pi * k / 30), level - half * math.sin(math.pi * k / 30)) for k in range(31)]
        c.path([(mid - half, foot), *arc, (mid + half, foot)], closed=True, color=None, width=0, fill="#BFE0F0", layer=FILL)
        c.path(arc, color="#0369A1", width=1.8)
        for sign in (-1, 1):
            for y in (1.75, 2.55):
                arrow(c, mid + sign * (half + 0.12 + pull), y, mid + sign * (half + 0.12), y)
        words(c, mid, 5.7, f"a pore, {name}")
        words(c, mid, 5.28, f"the water pulls with {value}")
    words(c, 3.4, 1.0, "water", colour="#0369A1")
    words(c, 10.0, 1.0, "water", colour="#0369A1")
    says(c, 13.35, 0.3, "computed for water that wets the wall, seen from the side")
