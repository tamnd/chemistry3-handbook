"""P5, Chapter 14, fig:unk-first-look. A coarse spectrum of carbon dioxide with the water of a room, and the places of the first look."""

from _p5_14 import BLUE, FULL, GREY, GRID, Frame, base, coarse, figure, page, say, says, side, tint

H = 2.9


@figure("p5-14-first-look", size=(FULL, H), kind="graph",
        alt="A spectrum from 450 to 4000 with two sharp gaps at 667 and 2349 and weak wide ones near 1600 and 3750. Six numbered pale fields: 1 the floor near 2700, 2 the bottom of the deepest gap at 2349, 3 from 550 to 1350, 4 from 2000 to 2400, 5 from 2500 to 3400, 6 the two places of water.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (450, 4000), (0, 100), (1.2, 1.0, 12.9, 5.6))
    light = [(v, 100 * 10 ** -(1.1 * a + 0.13 * w)) for v, a, w in zip(GRID, coarse("CO2"), coarse("H2O"))]
    for a, b, n, colour in ((550, 1350, "3", BLUE), (2050, 2430, "4", BLUE), (2500, 3400, "5", BLUE), (1390, 1830, "6", GREY), (3480, 3950, "6", GREY)):
        c.polygon([f(a, 0), f(b, 0), f(b, 100), f(a, 100)], color=tint(colour, 0.86), width=0.1, fill=tint(colour, 0.9))
        say(c, *(f((a + b) / 2, 100) + (0, 0.3)), n, pos="center", color=colour, size="normalsize")
    c.path([f(*p) for p in light], width=1.3)
    c.arrow(f(2700, 74), f(2700, 96), width=0.8)
    say(c, *f(2640, 66), "1  the floor", size="small")
    c.arrow(f(1990, 12), f(2300, 9), width=0.8)
    say(c, *(f(1960, 12)), "2  the bottom", pos="left")
    base(c, f, "wavenumber, cm⁻¹", range(500, 4000, 500))
    side(c, f, "", (0, 50, 100))
    say(c, 0.1, 6.75, "light that comes through, \\%")
    says(c, 0.1, 0.25, "calculated", pos="right")
