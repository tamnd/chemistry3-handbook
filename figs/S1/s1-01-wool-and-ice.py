"""S1, Chapter 1, fig:cho-wool-and-ice. The wool pot drips, and the ice pot gets smaller."""

from _s1 import Art, drop, page, pot, puddle, shadow, strip
from _s1_01 import TEA, TEA_EDGE, THIN_TEA, look_on, pour

from chb.figlib import FULL, figure

COLOURS = "real"
H = 1.7                                                     # the height of one row in inches


@figure("s1-01-wool-and-ice", size=(FULL, 2 * H), kind="story",
        alt="Four pictures. One: hot tea runs into the pink wool pot. Two: tea drips out of the wool on all sides and makes a puddle. Three: hot tea runs into the clear ice pot. "
            "Four: the ice pot is much smaller and stands in a light brown puddle of tea and water. Teddy is sad.")
def wool_and_ice(c):
    page(c, FULL, 2 * H)

    def bear(k, b):
        if k == 1:
            look_on(c, (b[0] + b[2]) / 2 + 1.9, b[1] + 0.7, "sad", 0.55)

    for row, m in ((0, "wool"), (1, "ice")):
        up = 2.54 * H * (1 - row)
        for n, (x0, y0, x1, _) in enumerate(strip(c, 2, FULL, H, top=1.5, y0=up, first=2 * row + 1, behind=bear)):
            a = Art(c, ((x0 + x1) / 2 - (0.7 if n == 0 else 0.6), y0 + 0.55), 0.56)
            if n == 0:
                shadow(a, 1.9, 0.03)
                pot(a, m, lid=False)
                pour(a, (x1 - a.at[0]) / a.s)
            elif m == "wool":
                puddle(a, 2.6, TEA, TEA_EDGE, y=-0.02)
                pot(a, m)
                for q in ((-1.35, 0.55), (-0.9, 0.95), (-0.35, 0.45), (0.2, 0.85), (0.7, 0.4), (1.25, 0.8), (1.0, 1.35), (-0.3, 1.45)):
                    drop(a, q, 0.15, TEA, TEA_EDGE)
            else:
                puddle(a, 2.6, THIN_TEA, TEA_EDGE, y=0.0)
                pot(a.sub((0, 0.03), 0.55), m)
