"""M3, Chapter 1, Section 1, check. The line of the force with a fine grid."""

# names
from _m3 import METAL, page, powers, says, words
from _m3_01 import force

from chb.figlib import BACK, FULL, figure
# end

H = 2.6


@figure("m3-01-check-which-floor", size=(FULL, H), kind="graph", aspect="auto",
        alt="A straight falling line between the way of stopping, from 0.5 to 20 millimetres, and the mean force, from 50 to 5000 newtons, with a fine grid on both axes that has powers of ten.")
def draw(c):
    page(c, FULL, H)
    at = powers(c, (1.9, 1.35, 12.7, 5.7), (0.5, 20), (50, 5000), [], [], "way of stopping in mm", "mean force in N", minor=False)
    for d in (0.5, 0.6, 0.7, 0.8, 0.9, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20):
        x = at(d, 50)[0]
        c.segment((x, 1.35), (x, 5.7), color="light", width=0.6, layer=BACK)
        if d in (0.5, 1, 2, 3, 5, 10, 20):
            words(c, x, 1.03, f"{d:g}")
    for f in (50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 2000, 3000, 4000, 5000):
        y = at(0.5, f)[1]
        c.segment((1.9, y), (12.7, y), color="light", width=0.6, layer=BACK)
        if f in (50, 100, 200, 500, 1000, 2000, 5000):
            words(c, 1.8, y, f"{f}", pos="left", gap=1.5)
    c.path([at(0.5, force(0.5)), at(20, force(20))], color=METAL, width=2.0)
    says(c, 13.35, 0.25, "model, for the question")
