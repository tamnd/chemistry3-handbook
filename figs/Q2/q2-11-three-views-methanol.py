"""Q2, Chapter 11, fig:chg-three-views. Methanol in a closed bottle with its hazard labels, as balls and sticks, and as a cloud."""

from _q2_11 import BACK, FULL, GREY, MARK, SMALL, atoms, cloud, look, np, page, rect, sticks, words
from _q2_11_ghs import pictogram

from chb.figlib import figure

COLOURS = "real"


@figure("q2-11-three-views-methanol", size=(FULL, 2.6), kind="three-views",
        alt="Three panels. Left a closed brown bottle with the word methanol and three hazard labels under it, a flame, a skull and a person with a star on the chest. Middle "
            "methanol as balls and sticks. Right a map of closed lines that crowd round carbon and oxygen and join in one outer line.")
def fig(c):
    page(c, FULL, 2.6)
    words(c, 2.0, 6.2, "What you hold")
    words(c, 6.3, 6.2, "What we draw")
    words(c, 11.0, 6.2, "What was computed")
    c.path([(0.85, 2.1), (3.15, 2.1), (3.15, 4.3), (2.45, 4.8), (2.45, 5.1), (1.55, 5.1), (1.55, 4.8), (0.85, 4.3)], closed=True, fill="#B87B3D", color="ink", width=1.1, layer=BACK)
    c.path([(1.4, 5.1), (2.6, 5.1), (2.6, 5.65), (1.4, 5.65)], closed=True, fill="#3A3D42", color="ink", width=0.9)
    c.path([(0.85, 2.7), (3.15, 2.7), (3.15, 3.8), (0.85, 3.8)], closed=True, fill="white", color="ink", width=0.7)
    words(c, 2.0, 3.25, "methanol")
    for x, code in ((0.75, "GHS02"), (2.0, "GHS06"), (3.25, "GHS08")):
        pictogram(c, x, 1.25, 0.62, code)
    words(c, 2.0, 0.3, "drawn, keep it closed", size=SMALL)
    sticks(c, "methanol", (6.3, 3.4), 1.02, look(20, 14), np.array([0.6, 0, 0]), r=0.36, names=True, width=2.6)
    words(c, 6.3, 0.3, "borders chosen by hand", size=SMALL)
    f = cloud(c, (8.75, 1.5), 0.8, 0)
    rect(c, 8.75, 1.5, 8.75 + 0.8 * 5.7, 1.5 + 0.8 * 4.6, color=GREY, width=0.6)
    for s, p in atoms("methanol"):
        if s != "H":
            q = f(p[0], p[1])
            c.circle(q, 0.035, color=None, fill="ink", layer=MARK)
            words(c, q[0], q[1] - 0.02, s, pos="below", gap=3)
    words(c, 11.0, 0.8, "one line = half of the", size=SMALL)
    words(c, 11.0, 0.3, "density inside it", size=SMALL)
