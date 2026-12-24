"""P6, Chapter 3, fig:prt-doors-of-a-ladder. The factors of three ladders."""

from _p6_03 import FACTOR, FULL, bars, equal_steps, exp, page, words

from chb.figlib import figure


@figure("p6-03-doors-of-a-ladder", size=(FULL, 2.8), kind="graph",
        alt="Three rows of bars that fall from the height one. For a step of 3 kT the second bar is 0.05 and the "
            "rest cannot be seen. For a step of 1 kT the bars are 1, 0.37, 0.14, 0.05. For a step of 0.2 kT more "
            "than fifteen bars stand side by side and fall slowly.")
def f(c):
    page(c, FULL, 2.8)
    for x, step, n, width, gap, total in ((0.6, 3, 4, 0.42, 0.14, "1.05"), (3.95, 1, 5, 0.42, 0.14, "1.58"),
                                          (7.75, 0.2, 21, 0.2, 0.05, "5.52")):
        assert f"{equal_steps(step)[0]:.2f}" == total
        bars(c, x, 1.7, [exp(-step * i) for i in range(n)], 3.6, width=width, gap=gap, color=FACTOR)
        middle = x + (n * (width + gap) - gap) / 2
        words(c, middle, 1.15, f"step {step} $kT$")
        words(c, middle, 0.5, f"$q$ = {total}", color=FACTOR)
    words(c, 0.4, 5.95, "Boltzmann factor", pos="right")
    words(c, 13.0, 5.95, "bars: the states 0, 1, 2 and so on", pos="left")
