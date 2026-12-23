"""P4, Chapter 3, fig:hon-check-pattern. A fan: the residuals of ln c with equal votes and an equal error of the signal."""

from _p4_03 import USED, WIDE, frame, left_over, line, np, page

from chb.figlib import figure

T = np.arange(2, 41, 2.0)
# invented: 100 exp(-0.08 t) with a scatter of 1, seed 37 of the generator of Python, rounded to 0.1
C = np.array([85.0, 72.2, 60.5, 51.4, 45.5, 37.3, 32.0, 27.1, 23.2, 20.1, 16.7, 13.4, 12.3, 11.6, 9.0, 6.7, 9.2, 4.9, 5.0, 3.7])
R = line(T, np.log(C)).r


@figure("p4-03-check-pattern", size=(WIDE, 1.9), kind="graph",
        alt="Twenty rings around a line of zero, against the time. For the first twenty minutes they lie on the line. After that they jump up and down "
            "more and more, with the largest jump, plus 0.3, near the end.")
def fan(c):
    page(c, WIDE, 1.9)
    f = frame(c, (0, 42), (-0.4, 0.4), (1.2, 0.9, 9.3, 4.1))
    f.axes("t", "", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(-0.3, 0, 0.3), yticklabels=("-0.3", "0", "0.3"), over=0.2)
    left_over(c, f, T, R, color=USED, hollow=True)
    c.text((1.4, 4.35), "residual of the logarithm", pos="right", gap=0, color="muted")
