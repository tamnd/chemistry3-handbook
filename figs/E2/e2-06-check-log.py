"""E2, Chapter 6: three steps of 140 ppm on the curve of the forcing."""

from _e2_06 import COMPUTED, FULL, STUFF, Plot, figure, force, np, page

H = 2.8


@figure("e2-06-check-log", size=(FULL, H), kind="graph",
        alt="A curve of the forcing against CO2 from 280 to 740 ppm that rises and gets flatter. Under it three level arrows of equal length: 1 from 280 to 420 ppm, 2 from 420 to 560, 3 from 560 to 700.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 12.6, 6.4), (240, 740), (0, 6))
    p.axes((280, 420, 560, 700), range(7), xlabel="CO₂ in ppm", ylabel="forcing in W/m²")
    x = np.linspace(280, 740, 200)
    p.points(x, force(x), COMPUTED, 1.9)
    for n, a in enumerate((280, 420, 560), 1):
        p.upright(a + 140, 0, float(force(a + 140)), "muted", 0.7)
        c.arrow(p.at(a + 4, 0.45), p.at(a + 136, 0.45), color=STUFF, width=2.0)
        p.text(a + 70, 0.95, str(n), STUFF)
