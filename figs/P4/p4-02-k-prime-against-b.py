"""P4, Chapter 2, fig:fad-k-prime-against-b. Three answers: a line through zero, a line with a foot, a curve that gets flat."""

from _p4_02 import FORMED, FULL, HIDDEN, USED, dots, frame, lines, page

from chb.figlib import figure

B = (0.05, 0.1, 0.15, 0.2, 0.25, 0.3)
PANELS = ((lambda b: 0.12 * b, USED, ("order one in B",)), (lambda b: 0.012 + 0.08 * b, FORMED, ("and a way without B",)),
          (lambda b: 0.045 * b / (0.08 + b), HIDDEN, ("a place gets full",)))


@figure("p4-02-k-prime-against-b", size=(FULL, 2.1), kind="graph",
        alt="Three graphs of the constant k prime against the amount of B, each with six points. In the first the points lie on a line through zero. "
            "In the second they lie on a line that starts at 0.012 above zero. In the third they rise fast at first and then bend to the right.")
def answers(c):
    page(c, FULL, 2.1)
    for i, (law, col, words) in enumerate(PANELS):
        x0 = 0.95 + 4.5 * i
        f = frame(c, (0, 0.3), (0, 0.04), (x0, 0.85, x0 + 3.0, 3.95))
        f.axes("[\\mathrm{B}]_0" if i == 2 else "", "k'", xticks=(0, 0.1, 0.2, 0.3), yticks=(0, 0.02, 0.04), yticklabels=["0", "0.02", "0.04"] if i == 0 else ["", "", ""],
               over=0.2)
        f.curve(law, 0, 0.3, color=col, width=1.4)
        dots(c, f, B, [law(b) for b in B], color=col)
        lines(c, x0 + 1.5, 5.0, *words, pos="center", color=col)
