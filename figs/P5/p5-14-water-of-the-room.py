"""P5, Chapter 14, fig:unk-water. The lines of the water in seven metres of the air of a room, traced."""

from _p5_14 import BLUE, FULL, RED, figure, lines, mark, page, say, says, strip

H = 2.9


@figure("p5-14-water-of-the-room", size=(FULL, H), kind="graph",
        alt="Two strips, from 3360 to 3660 and from 3670 to 4050, full of lines at places with no order. One mark at 3698 has the words carbon dioxide.")
def draw(c):
    page(c, FULL, H)
    strip(c, "h2o", 4.55, 1.9, 3360, 3660, range(3400, 3651, 50), "", x0=0.4, strips=["2"])
    x = strip(c, "h2o", 1.35, 1.9, 3670, 4050, range(3700, 4051, 50), "", x0=0.4, strips=["1"])
    v = lines("h2o")["10-A"]
    mark(c, x(v), 3.42, RED, r=-0.09)
    say(c, x(v) + 0.2, 3.62, "carbon dioxide", color=RED)
    say(c, 0.4, 6.95, "seven metres of the air of a room", color=BLUE)
    say(c, 0.1, 0.35, "wavenumber, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.35, "measured")
