"""Q1, Chapter 7, fig:gue-error-everywhere. The sum of four bells for hydrogen and three questions to it."""

from _q1_07 import FULL, GAIN, GREY, INK, KINETIC, SUMS, bar, bells, frame, page, right, text

from chb.figlib import figure

H = 2.7
G = bells(4)
PARTS = (float(SUMS[4]["energy_hartree"]) / -0.5, (G(0) / right(0)) ** 2, (G(8) / right(8)) ** 2)
assert [round(p, 3) for p in PARTS] == [0.999, 0.844, 0.025] or [round(p, 2) for p in PARTS] == [1.0, 0.84, 0.03] or [round(p, 2) for p in PARTS] == [1.0, 0.84, 0.02]


@figure("q1-07-error-low-energy-right-function", size=(FULL, H), kind="graph",
        alt="Three bars beside a line at 1, the right value. The energy of the sum of four bells reaches 0.999 of it, the density at the nucleus 0.84, and the density at 8 bohr only 0.025.")
def everywhere(c):
    page(c, FULL, H)
    f = frame(c, (0, 3), (0, 1.1), (1.8, 1.6, 12.4, 6.0))
    f.axes("", r"\mathrm{part\ of\ the\ right\ value}", xticks=[], yticks=[0, 0.5, 1], over=0.2)
    c.segment(f(0, 1), f(3, 1), color=INK, width=1.2, dash="dashed")
    for i, (p, one, two, col) in enumerate(zip(PARTS, ("the energy", "the density", "the density"), ("", "at the nucleus", "at 8 bohr"), (GAIN, GREY, KINETIC))):
        x = f(i + 0.5, 0)[0]
        bar(c, x, f(0, 0)[1], f(0, p)[1], 1.3, col)
        text(c, x, f(0, p / 2 if p > 0.3 else p)[1] + (0 if p > 0.3 else 0.35), (f"{p:.3f}", f"{p:.2f}", f"{p:.3f}")[i], INK)
        text(c, x, 1.1, one, INK)
        if two:
            text(c, x, 0.62, two, INK)
