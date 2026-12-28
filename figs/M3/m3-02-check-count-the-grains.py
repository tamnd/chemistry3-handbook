"""M3, Chapter 2, Section 2.2. How many crystals?"""

# names
from _m3 import page, says
from _micro import SHADES, cells, grains, rows

from chb.figlib import FULL, figure
# end

H = 2.1


@figure("m3-02-check-count-the-grains", size=(FULL, H), kind="drawing",
        alt="A field with six patches in shades of grey and black borders. Short lines in each patch show the direction of its rows of atoms. Two patches with a common side have lines in the same direction, and all others differ.")
def draw(c):
    page(c, FULL, H)
    polys = cells([(1.5, 3.1), (2.6, 0.9), (5.3, 2.7), (6.9, 0.7), (8.6, 3.0), (11.0, 1.5)], 12.8, 4.2)
    grains(c, polys, 0.33, 0.8, fill=lambda i: (SHADES[0], SHADES[3], SHADES[2], SHADES[6], SHADES[4], SHADES[1])[i], width=1.3)
    for p, angle in zip(polys, (15, 105, 55, 160, 55, 85), strict=True):
        rows(c, p, 0.33, 0.8, angle, 0.33, color="#374151", width=0.8, inset=0.22)
    says(c, 13.35, 0.3, "drawn, for the question")
