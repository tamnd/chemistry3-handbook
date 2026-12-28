"""T4, Chapter 1, problem. The thermometer at the top of a perfect still."""

from _t4_01 import FULL, MASS, figure, page, plot, says

H = 2.75
STEPS = [(0, 26, 80.1), (26, 48, 110.6), (48, 74, 218.0)]


@figure("t4-01-problem-thermometer", size=(FULL, H), kind="graph", aspect="auto",
        alt="A graph of the temperature at the top of a still against the share of the liquid that has gone over. The curve has three flat steps, at 80, at 111 and at 218 degrees Celsius. After the last step it climbs to 260 and ends at 80 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.6, 12.8, 6.0), (0, 100), (0, 300), range(0, 101, 20), (0, 50, 100, 150, 200, 250, 300), "share that has gone over, percent", "temperature, °C", grid=True)
    pts = []
    for a, b, t in STEPS:
        pts += [at(a + 0.6, t), at(b - 0.6, t)]
    c.path(pts + [at(76, 235), at(80, 260)], color=MASS, width=2.0)
    says(c, 13.2, 0.3, "model of a perfect still, with an invented mixture")
