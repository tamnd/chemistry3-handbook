"""P3, Chapter 14, fig:cou-problem-unknown-line. The dots of a metal without its name."""

from _p3_14 import FULL, GIBBS, figure, gibbs, page, pl

W, H = 0.9 * FULL, 2.9
METAL_OF = "ZnO"
assert abs(gibbs(METAL_OF, 1400) - gibbs(METAL_OF, 1300) - 39) < 3


@figure("p3-14-problem-unknown-line", size=(W, H), kind="graph",
        alt="Dots for an oxide without a name, one every 100 K from 400 to 1400 K, for 1 mole of oxygen. They rise in a straight row from minus 620 kilojoules at 400 K to minus 448 at 1200 K, and from there more steeply to minus 367 at 1400 K.")
def unknown(c):
    page(c, W, H)
    f = pl.Frame(c, (300, 1500), (-650, -350), box=(1.6, 0.95, 11.2, 6.7))
    for t in range(300, 1501, 100):
        c.segment(f(t, -650), f(t, -350), color="light", width=0.4)
    for g in range(-650, -349, 25):
        c.segment(f(300, g), f(1500, g), color="light", width=0.4)
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(300, 1501, 200), yticks=range(-650, -349, 50), over=0.25)
    c.points([f(t, gibbs(METAL_OF, t)) for t in range(400, 1401, 100)], r=3.0, color=GIBBS)
