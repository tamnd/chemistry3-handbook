"""A1, Chapter 9, fig:grv-heat-steps-answer. The same curve with a formula on each flat piece and the water that leaves."""

from _a1_09 import STRUT, TITRANT
from _a1_09_heat import MASS, STEPS, H, draw

from chb.figlib import FULL, figure


@figure("a1-09-answer-heat-steps", size=(FULL, H), aspect="auto", kind="graph",
        alt="The curve of the problem with words. The flat pieces are copper sulfate with five waters, with three waters, with one water, and without water. At the slopes two waters, two waters and one water leave.")
def answer(c):
    f = draw(c)
    for t, m, words in ((82, MASS[1], r"$\mathrm{CuSO_4\cdot 3\,H_2O}$"), (135, MASS[2], r"$\mathrm{CuSO_4\cdot H_2O}$"), (238, MASS[3], r"$\mathrm{CuSO_4}$")):
        c.text((f(t, m)[0], f(t, m)[1] + 0.32), STRUT + words, pos="right")
    c.text((f(62, 0)[0], f(0, 25.2)[1]), STRUT + r"$\mathrm{CuSO_4\cdot 5\,H_2O}$", pos="right")
    for (a, b), m, n, gas in zip(STEPS, MASS, MASS[1:], ("2", "2", ""), strict=False):
        p = f((a + b) / 2, (m + n) / 2)
        c.text((p[0] - 0.3, p[1] - 0.2), "$-\\,%s\\mathrm{H_2O}$" % (gas and gas + "\\,"), pos="left", color=TITRANT)
