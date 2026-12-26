"""E2, Chapter 6: the push of two invented gases in the 400 years after the stop."""

from _e2_06 import BACK, BLUE, FINE, FULL, STUFF, Plot, figure, np, page

H = 3.0


@figure("e2-06-problem-after-a-stop", size=(FULL, H), kind="graph",
        alt="Two curves that begin at 1 watt for each square metre. S falls to nearly nothing within 40 years. L falls slowly: 0.64 after 100 years, 0.45 after 200, 0.30 after 400, above a dashed line at 0.25.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 12.6, 6.9), (0, 400), (0, 1))
    p.axes(range(0, 401, 50), (0, 0.25, 0.5, 0.75, 1), xlabel="years after the stop", ylabel="push in W/m²")
    for v in (0.25, 0.5, 0.75, 1):
        c.segment(p.at(0, v), p.at(400, v), color="#D5D8DD", width=0.5, layer=BACK)
    for v in range(50, 401, 50):
        c.segment(p.at(v, 0), p.at(v, 1), color="#D5D8DD", width=0.5, layer=BACK)
    t = np.linspace(0, 400, 500)
    p.points(t, np.exp(-t / 9), BLUE, 1.9)
    p.points(t, 0.25 + 0.75 * np.exp(-t / 150), STUFF, 1.9)
    p.level(0.25, 0, 400, STUFF, 0.9)
    p.text(28, 0.12, "S", BLUE)
    p.text(118, 0.67, "L", STUFF)
    p.text(395, 0.19, "the quarter of L that stays", STUFF, pos="left", size=FINE)
