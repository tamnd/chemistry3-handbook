"""B3, Chapter 2, fig:dhm-problem-curves. The helix of twenty pairs in 0.05 mol/L of salt, and the same helix with one wrong pair. The second one melts at 50.0 degrees, a number set for this problem."""

from _b3 import EDGE, PROTEIN, WRONG, note, page
from _b3_01 import plot, words
from _b3_02 import TWENTY, melts, opened
from chb.figlib import FULL, figure


@figure("b3-02-problem-one-pair-wrong", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two curves of the share of open helices rise from zero to one. Curve 1 passes one half at 50.0 degrees, and curve 2 at 57.2 degrees.")
def one_pair_wrong(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.2, 1.2, 11.9, 4.7, (40, 70), (0, 1), [40, 45, 50, 55, 60, 65, 70], [0, 0.25, 0.5, 0.75, 1], "", "share of open helices")
    for t in range(40, 71):
        c.segment(at(t, 0), at(t, 0.015 if t % 5 else 0.03), color=EDGE, width=0.6)
    c.segment(at(40, 0.5), at(70, 0.5), color=EDGE, width=1.0, dash="dashed")
    right = melts(*TWENTY, 0.05)
    if abs(right - 57.2) > 0.06:
        raise ValueError("not the number of the text")
    # the wrong pair makes the enthalpy a little less negative, too
    for name, h, tm, ink in (("1", -600.0, 50.0, WRONG), ("2", TWENTY[0], right, PROTEIN)):
        c.path([at(40 + k / 4, opened(40 + k / 4, h, tm)) for k in range(121)], color=ink, width=2.2)
        p = at(tm, 0.5)
        c.segment(p, at(tm, 0), color=ink, width=0.9, dash="dashed")
        c.circle(p, 0.1, fill="white", color=ink, width=1.6)
        q = at(tm + 2.0, 0.75)
        words(c, q[0] - 0.25, q[1] + 0.2, name, "left", ink)
    words(c, 13.1, 0.4, "temperature, °C", "left")
    note(c, 9.6, 0.4, "computed for this page")
