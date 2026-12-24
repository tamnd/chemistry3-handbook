"""E2, Chapter 6: the forcing of CO2 against its amount, with three doublings."""

from _e2_06 import COMPUTED, FINE, FULL, STUFF, Plot, figure, force, np, page

H = 3.0


@figure("e2-06-log-curve", size=(FULL, H), kind="graph",
        alt="A curve that rises and gets flatter, from 0 at 280 ppm to 11.1 watts for each square metre at 2240 ppm. Dashed lines at 560, 1120 and 2240 ppm meet it at 3.7, 7.4 and 11.1: the steps upward are equal, and the steps to the right double. A dot at 426 ppm and 2.2 is named 2025.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 12.6, 6.95), (0, 2400), (0, 12))
    p.axes((0, 280, 560, 1120, 2240), range(0, 13, 2), xlabel="CO₂ in ppm", ylabel="forcing in W/m²")
    p.points(np.linspace(280, 2400, 400), force(np.linspace(280, 2400, 400)), COMPUTED, 1.9)
    low = 0.0
    for n in (1, 2, 3):
        x, y = 280 * 2**n, float(force(280 * 2**n))
        p.level(y, 0, x, "muted", 0.7)
        p.upright(x, 0, y, "muted", 0.7)
        c.arrow(p.at(90 * n - 20, low + 0.06), p.at(90 * n - 20, y - 0.06), color=STUFF, both=True, width=1.1)
        p.text(90 * n + 5, (low + y) / 2, f"{y - low:.1f}", STUFF, pos="right", size=FINE)
        c.arrow(p.at(x / 2 + 10, 0.55), p.at(x - 10, 0.55), color="#1D4ED8", both=True, width=1.1)
        p.text(0.75 * x, 1.05, "twice" if n > 1 else "", "#1D4ED8", size=FINE)
        low = y
    p.dots([425.6], [float(force(425.6))], 2.8)
    p.text(500, 2.15, "2025", pos="right")
