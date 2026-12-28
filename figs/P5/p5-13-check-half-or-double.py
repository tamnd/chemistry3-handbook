"""P5, Chapter 13, fig:sky-check-amount. Three curves without their amounts."""

from _p5_13 import FULL, Frame, base, edge, figure, page, say, says, side, stop

H = 2.6


@figure("p5-13-check-half-or-double", size=(FULL, H), kind="graph",
        alt="Three curves with one flat bottom of about 217 kelvin. Going to the right, they rise to 288 kelvin and reach it at 68 for A, at 76 for B and at 92 for C.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 110), (205, 295), (1.3, 0.95, 12.8, 5.4))
    for ppm, name, colour, dash in ((140, "A", "#7C3AED", "dashed"), (280, "B", "ink", "solid"), (1120, "C", "#9A3412", "dash dot")):
        line = [(0.5 * k, stop(ppm, 0.5 * k)[1]) for k in range(221)]
        c.path([f(*p) for p in line], color=colour, width=1.6, dash=dash)
        e = edge(ppm)
        c.segment(f(e, 288.15), f(e, 205), color="light", width=0.7)
        say(c, *(f(e, 288.15) + (0, 0.3)), name, pos="center", color=colour)
        say(c, *(f(e, 212) + (0.08, 0)), f"{e:.0f}", size="footnotesize", color=colour)
    base(c, f, "distance from the middle, cm⁻¹", range(0, 101, 20))
    side(c, f, "", (220, 240, 260, 280))
    say(c, 0.2, 6.1, "temperature of the last stop, K")
    says(c, 13.2, 6.1, "calculated with the small model")
