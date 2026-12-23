"""Q1, Chapter 11, fig:pic-data-lab. The frame of the lab with the points of the known curve."""

from _q1_11 import FULL, TOTAL, figure, frame, known, level_axis, np, page, text, upright

H = 3.6
PLACES = (1, 1.2, 1.4, 1.6, 1.8, 2, 3, 4, 6, 10)
assert [round(known(x), 4) for x in PLACES] == [-1.1245, -1.1649, -1.1745, -1.1686, -1.1551, -1.1381, -1.0573, -1.0164, -1.0008, -1.0]


@figure("q1-11-data-lab-five-functions", size=(FULL, H), kind="graph",
        alt="An empty frame on squared paper: energy in hartree from minus 1.2 to minus 0.7 upwards, distance from 0 to 10 bohr to the right. Ten points of the known curve are in it, with the lowest one at 1.4 bohr. A dashed line at minus 1 marks two free atoms.")
def paper(c):
    page(c, FULL, H)
    f = frame(c, (0, 10), (-1.2, -0.7), (1.5, 1.1, 12.9, 8.2))
    for y in np.arange(-1.2, -0.699, 0.02):
        c.segment(f(0, y), f(10, y), color="light", width=0.3, layer=0)
    for x in np.arange(0, 10.01, 0.2):
        c.segment(f(x, -1.2), f(x, -0.7), color="light", width=0.3, layer=0)
    upright(c, f, (-1.2, -1.1, -1.0, -0.9, -0.8, -0.7), name="E", unit=r"E_\mathrm{h}", digits=1)
    level_axis(c, f, range(9), grid=True)
    c.segment(f(9, -1.2), f(9, -0.7), color="light", width=0.4, layer=0)
    c.segment(f(10, -1.2), f(10, -0.7), color="light", width=0.4, layer=0)
    c.segment(f(0, -1), f(10, -1), color="#6B7280", width=0.9, dash="dashed")
    for x in PLACES:
        c.point(f(x, known(x)), color=TOTAL, r=2.6)
    text(c, *f(7.6, -1), "two free atoms", "#4B5563", "below", gap=6, halo=True)
    text(c, *f(2.2, -1.155), "known points", TOTAL, "right", gap=4, halo=True)
