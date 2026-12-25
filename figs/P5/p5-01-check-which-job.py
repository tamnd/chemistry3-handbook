"""P5, Chapter 1, fig:wlt-check-which-job. Six kinds of light and four jobs."""

from _p5_01 import FULL, GREY, JUMP, LOST, SHAKE, TURN, box, figure, page, photon, say

H = 2.2
LIGHT = ("2.6 mm", "15 µm", "4.6 µm", "550 nm", "154 nm", "58.4 nm")
WAVES = (1, 2, 4, 6, 9, 13)
JOBS = (("turns", TURN), ("shakes", SHAKE), ("electron lifted", JUMP), ("electron gone", LOST))


@figure("p5-01-check-which-job", size=(FULL, H), kind="drawing",
        alt="Six cards with a photon and its wavelength: 2.6 millimetres, 15 micrometres, 4.6 micrometres, 550 nanometres, 154 nanometres and 58.4 nanometres. Below them four boxes with the jobs: turns, shakes, electron lifted, electron gone.")
def draw(c):
    page(c, FULL, H)
    for k, (words, waves) in enumerate(zip(LIGHT, WAVES, strict=True)):
        x = 1.2 + 2.24 * k
        box(c, x, 4.05, 2.0, 2.0, "", colour=GREY)
        photon(c, (x - 0.8, 4.5), (x + 0.8, 4.5), "ink", waves=waves, height=0.13, width=1.0)
        say(c, x, 3.55, words, pos="center", size="normalsize")
    for k, (words, colour) in enumerate(JOBS):
        box(c, 1.75 + 3.37 * k, 1.1, 3.0, 0.9, "", colour=colour, strong=True)
        say(c, 1.75 + 3.37 * k, 1.1, words, pos="center", color=colour)
