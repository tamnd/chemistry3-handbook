"""P5, Chapter 5, fig:hcl-halides. The first bands of four hydrogen halides on one axis, without names, for a problem."""

from _p5_05 import FULL, Frame, band, base, figure, page, says, teeth

H = 2.4
ALL = ((2309.014, 39.6435, 6.4263650, 0.16886), (2648.975, 45.2175, 8.464884, 0.23328), (2990.9463, 52.8186, 10.59341, 0.30718),
       (4138.32, 89.88, 20.9557, 0.798))                             # huberherzberg2026: the iodide, the bromide, the chloride, the fluoride


@figure("p5-05-bands-of-the-hydrogen-halides", size=(FULL, H), kind="spectrum",
        alt="Four bands on an axis from 2000 to 4400, each with two hills and a hole, all of the same height. Their middles stand near 2230, 2559, 2886 and 3959. The teeth are close in the first band and get farther apart from band to band; in the last one they stand about 40 apart.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (2000, 4400), (0, 1), (0.5, 1.25, 12.8, 4.9))
    for we, wexe, be, alpha in ALL:
        teeth(c, band(we - 2 * wexe, be - alpha / 2, be - 1.5 * alpha, 298, 4 * be ** 3 / we ** 2), f, "ink", 0.8, 0.03)
    base(c, f, "place, cm⁻¹", range(2000, 4201, 400))
    says(c, 0.5, 0.35, "calculated from the constants for 298 K", pos="right")
