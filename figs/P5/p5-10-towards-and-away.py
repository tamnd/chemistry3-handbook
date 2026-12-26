"""P5, Chapter 10, fig:wid-towards. Three molecules in one beam and the wavenumber that each of them takes."""

from _p5 import molecule, photon
from _p5_10 import FLY, FULL, GREY, INK, MEET, C, W, figure, page, say, says

H = 2.8
ROWS = (("flies against the light", -1, 300, MEET), ("flies to the side", 0, 0, INK), ("flies with the light", 1, -300, FLY))


@figure("p5-10-towards-and-away", size=(FULL, H), kind="particles",
        alt="Light comes from the left and meets three molecules. The one that flies against the light takes 2142.998 waves per centimetre, the one that flies to the side takes 2143.000, and the one that flies with the light takes 2143.002.")
def draw(c):
    page(c, FULL, H)
    say(c, 1.3, 6.8, "the light", color=GREY)
    say(c, 5.0, 6.8, "the molecule", color=GREY)
    say(c, 10.9, 6.8, "what it takes, in cm⁻¹", color=GREY)
    a, b = 8.9, 12.9
    for k, (words, way, v, colour) in enumerate(ROWS):
        y = 5.45 - 2.0 * k
        photon(c, (0.3, y), (2.6, y), colour=GREY, waves=6)
        molecule(c, 5.0, y, bond=0.75)
        if way:
            c.arrow((5.0 + way * 0.75, y), (5.0 + way * 1.8, y), color=colour, width=2.0)
        else:
            c.arrow((5.0, y + 0.45), (5.0, y + 1.0), color=colour, width=2.0)
        say(c, 5.0, y - 0.72, words, color=colour)
        c.segment((a, y), (b, y), color=GREY, width=1.0)
        for t in range(-2, 3):
            c.segment(((a + b) / 2 + t * 0.9, y - 0.07), ((a + b) / 2 + t * 0.9, y + 0.07), color=GREY, width=0.8)
        shift = -2143 * v / C
        x = (a + b) / 2 + 0.9 * shift / 0.00125
        c.segment((x, y), (x, y + 0.62), color=colour, width=2.4)
        say(c, x, y - 0.42, f"{2143 + shift:.3f}", color=colour)
    says(c, W - 0.3, 0.25, "calculated for 300 m/s")
