"""P5, Chapter 1, fig:wlt-called-light-goes-along. Six lifted molecules that fall by themselves, and six that are called."""

from _p5_01 import FULL, GREY, JUMP, MARK, SHAKE, figure, math, page, photon, say

H = 2.9
PLACES = ((4.9, 0.55), (6.3, 1.75), (7.6, 0.75), (8.9, 1.95), (10.1, 0.5), (11.2, 1.5))
WAYS = (140, 75, 250, 20, -60, 205)


@figure("p5-01-called-light-goes-along", size=(FULL, H), kind="drawing",
        alt="Two rows with six ringed molecules each. Above, one photon leaves each molecule, and each goes another way. Below, one photon comes from the left, and beside it the photons of all six molecules go to the right, in the same direction and in step.")
def draw(c):
    page(c, FULL, H)
    for y0, words in ((3.95, "by themselves"), (0.35, "called")):
        say(c, 0.1, y0 + 2.4, words, size="normalsize")
        for (x, y), way in zip(PLACES, WAYS, strict=True):
            c.circle((x, y0 + y), 0.17, color=SHAKE, width=1.4, fill="white", layer=MARK)
            u = (math.cos(math.radians(way)), math.sin(math.radians(way))) if y0 > 2 else (1.0, 0.0)
            photon(c, (x + 0.25 * u[0], y0 + y + 0.25 * u[1]), (x + 1.45 * u[0], y0 + y + 1.45 * u[1]), JUMP, waves=4, height=0.09, width=1.0, head=0.2)
    photon(c, (0.3, 1.6), (3.9, 1.6), GREY, waves=12, height=0.09, width=1.0, head=0.2)
    say(c, 0.3, 1.1, "light that comes", color=GREY)
