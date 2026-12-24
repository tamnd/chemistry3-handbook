"""Q1, Chapter 9, fig:nud-neighbours. Two atoms at three moments: their clouds lean together or against each other."""

from _q1_09 import FULL, GAIN, INK, KINETIC, lean, page, text

from chb.figlib import figure

H = 2.0
# Two dipoles in one line: the energy is -2 m1 m2 / R^3 (in the units of m e a0 and hartree). The same sense lowers it.
energy = lambda m1, m2: -2 * m1 * m2
assert energy(1, 1) < 0 and energy(-1, -1) < 0 and energy(1, -1) > 0


@figure("q1-09-why-the-neighbours-attract", size=(FULL, H), kind="particles",
        alt="Three pairs of atoms. In the first pair both clouds lean to the right, in the second both lean to the left. Under these two stands: often, and the atoms attract. In the third pair the clouds lean toward each other, and the atoms push. Under it stands: less often.")
def neighbours(c):
    page(c, FULL, H)
    r, m = 0.78, 0.2
    for i, (a, b, col, words) in enumerate(((0, 0, GAIN, "one moment: they pull"), (180, 180, GAIN, "a later one: they pull"), (0, 180, KINETIC, "less often: they push"))):
        x = 1.2 + 4.6 * i
        lean(c, x, 2.7, r, m, a)
        lean(c, x + 2.2, 2.7, r, m, b)
        assert (energy(1 if a == 0 else -1, 1 if b == 0 else -1) < 0) == (col == GAIN)
        s = 1 if col == GAIN else -1
        for y0, q in ((x + 0.1, 1), (x + 2.1, -1)):
            c.arrow((y0 - 0.35 * q * s, 4.2), (y0 + 0.45 * q * s, 4.2), color=col, width=1.6)
        text(c, x + 1.1, 0.75, words, INK)
