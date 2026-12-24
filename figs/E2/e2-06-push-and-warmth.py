"""E2, Chapter 6: the warming of six decades against the push, with three lines."""

from _e2_06 import COMPUTED, FINE, FULL, STUFF, Plot, figure, np, page, words

H = 3.2


@figure("e2-06-push-and-warmth", size=(FULL, H), kind="graph",
        alt="Six dots climb from 0.32 watts and 0.22 degrees in the 1960s to 2.41 watts and 1.06 degrees for 2015 to 2024. Three lines begin at the first dot: a flat one for a bare ball, a steep one for an earth in balance, and between them a line that lies near the dots.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 10.6, 7.35), (0, 2.8), (0, 1.8))
    p.axes((0, 0.5, 1, 1.5, 2, 2.5), (0, 0.5, 1, 1.5), xlabel="push of all things together, in W/m²", ylabel="warming in degrees")
    x, y = np.array([0.32, 0.51, 0.96, 1.42, 1.85, 2.41]), np.array([0.22, 0.28, 0.50, 0.65, 0.85, 1.06])
    for slope, end, color, dash, name, more in ((0.27, 2.65, COMPUTED, "dashed", "a bare ball,", "0.27 for each W/m²"), (0.41, 2.65, STUFF, "solid", "our line,", "0.41"), (0.77, 2.3, COMPUTED, "dashed", "an earth in balance,", "0.77")):
        top = 0.22 + slope * (end - 0.32)
        p.points([0.32, end], [0.22, top], color, 1.5, dash)
        u, v = p.at(end, top)
        words(c, u + 0.12, v + 0.05, name, color, pos="right", size=FINE)
        words(c, u + 0.12, v - 0.38, more, color, pos="right", size=FINE)
    p.dots(x, y, 3.0)
    for a, b, name, side in ((0.32, 0.22, "1960s", -1), (0.96, 0.50, "1980s", -1), (2.41, 1.06, "2015\u20132024", 1)):
        p.text(a + (0.07 if side < 0 else -0.05), b + (-0.09 if a < 0.5 else -0.2 if side < 0 else 0.13), name, pos="right" if side < 0 else "left", size=FINE)
