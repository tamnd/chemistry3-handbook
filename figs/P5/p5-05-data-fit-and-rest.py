"""P5, Chapter 5, fig:hcl-data-rest. What is left of each light line after the fit with four constants."""

from _p5_05 import FULL, LIGHT, P_COLOUR, R_COLOUR, Frame, figure, measured_places, page, say, says, side

H = 3.0


@figure("p5-05-data-fit-and-rest", size=(FULL, H), kind="graph",
        alt="Nineteen dots around a line at zero. Across, the place of the line from 2640 to 3060 waves in a centimetre. Up, what is left, from minus 0.01 to 0.01. All dots lie between minus 0.007 and 0.007, some above and some below, without a bow.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (2640, 3060), (-0.01, 0.01), (1.5, 1.25, 12.7, 6.25))
    side(c, f, "what is left, cm⁻¹", (-0.01, -0.005, 0, 0.005, 0.01))
    c.segment(f(2640, 0), f(3060, 0), color="muted", width=0.9)
    c.segment(f(2640, -0.01), f(3060, -0.01), width=0.8)
    for x in range(2700, 3001, 100):
        c.tick(f(x, -0.01), (0, 1))
        say(c, *(f(x, -0.01) - (0, 0.27)), f"{x}", pos="center", size="footnotesize")
    say(c, 12.7, 0.6, "place of the line, cm⁻¹", pos="left", color="mutedtext")
    o, b0, b1, d, most = LIGHT
    rest = {}
    for (letter, j), place in measured_places().items():
        up = j + 1 if letter == "R" else j - 1
        x, y = j * (j + 1), up * (up + 1)
        rest[letter, j] = place - (o + b1 * y - d * y * y - b0 * x + d * x * x)
        p, colour = f(place, rest[letter, j]), P_COLOUR if letter == "P" else R_COLOUR
        c.circle(p, 0.09, color=colour, width=1.2, fill="white" if letter == "P" else colour)
    assert abs(max(abs(r) for r in rest.values()) - most) < 1e-9 and most < 0.007
    say(c, *(f(2700, 0.0085)), "P branch, open", color=P_COLOUR)
    say(c, *(f(2930, 0.0085)), "R branch, filled", color=R_COLOUR)
    says(c, 1.5, 0.35, "measured, minus the fit", pos="right")
