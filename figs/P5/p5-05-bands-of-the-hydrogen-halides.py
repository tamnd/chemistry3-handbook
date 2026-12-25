"""P5, Chapter 5, fig:hcl-halides. The first bands of four hydrogen halides on one axis, without names, for a problem."""

from _p5_05 import FULL, PAIRS, Frame, band, base, figure, page, says, teeth

H = 2.4


@figure("p5-05-bands-of-the-hydrogen-halides", size=(FULL, H), kind="spectrum",
        alt="Four bands on an axis from 2000 to 4400, each with two hills and a hole, all of the same height. Their middles stand near 2230, 2559, 2886 and 3959. The teeth are close in the first band and get farther apart from band to band; in the last one they stand about 40 apart.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (2000, 4400), (0, 1), (0.5, 1.25, 12.8, 4.9))
    for name, middle in (("HI", 2230), ("HBr", 2559), ("HCl", 2886), ("HF", 3959)):
        one = PAIRS[name]
        assert abs(one.step() - middle) < 1.5, one.step()
        teeth(c, band(one.step(), one.b(0), one.b(1), 298, one.d), f, "ink", 0.8, 0.03)
    base(c, f, "place, cm⁻¹", range(2000, 4201, 400))
    says(c, 0.5, 0.35, "calculated from the constants for 298 K", pos="right")
