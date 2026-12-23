"""P4, Chapter 3, fig:hon-end-moves-the-line. ln(E - x) of run 26 with five ends, and the line of each."""

from _p4_03 import BACK, C26, FULL, HIDDEN, T26, USED, frame, line, math, np, page

from chb.figlib import figure

ENDS = (-2, -1, 0, 1, 2)
FITS = {d: line(T26, np.log(C26 + d)) for d in ENDS}
assert [f"{-FITS[d].b:.4f}" for d in ENDS] == ["0.0943", "0.0921", "0.0900", "0.0881", "0.0863"]
assert f"{math.log(C26[-1] - 2):.2f} {math.log(C26[-1] + 2):.2f}" == "2.23 2.59"


@figure("p4-03-end-moves-the-line", size=(FULL, 2.6), kind="graph",
        alt="The logarithm of what is left against the time, for five ends from 2 mmHg too small to 2 mmHg too large. The dots of all five lie on top "
            "of each other at the start and spread at the end. The line of the smallest end is the steepest, with 0.0943, that of the largest end "
            "the flattest, with 0.0863.")
def ends(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 40), (2, 6), (0.95, 0.95, 9.3, 5.85))
    f.axes("t", "\\ln\\,(E-x)", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(2, 3, 4, 5, 6), over=0.2)
    for d, colour in ((-2, BACK), (-1, "muted"), (0, "ink"), (1, "muted"), (2, USED)):
        a = FITS[d]
        c.segment(f(0, a.a), f(39.5, a.a + 39.5 * a.b), color=colour, width=1.1 if abs(d) != 1 else 0.6)
        for t, y in zip(T26, C26 + d, strict=True):
            c.point(f(t, math.log(y)), color=colour, r=1.4 if abs(d) != 1 else 0.9)
    for y, d, colour, name in ((5.2, 2, USED, "+2 mmHg"), (4.2, 0, "ink", "0"), (3.2, -2, BACK, "-2 mmHg")):
        c.text((10.2, y), "end " + name.replace("-", "\u2212") if d else "end of the paper", pos="right", gap=0, color=colour)
        c.label((10.2, y - 0.42), f"k = {-FITS[d].b:.4f}", pos="right", gap=0, color=colour)
    c.brace(tuple(f(39.9, math.log(C26[-1] + 2))), tuple(f(39.9, math.log(C26[-1] - 2))), color=HIDDEN)
