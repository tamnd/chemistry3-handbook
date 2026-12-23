"""P4, Chapter 12, fig:cro-solvents. Azide ion with 1-bromobutane in five solvents (wikipediasolventeffects2026)."""

from _p4_12 import FORWARD, FULL, HIDDEN, frame, math, page, tens

from chb.figlib import figure

DATA = (("methanol", 33, 1, True), ("water", 78, 7, True), ("dimethyl sulfoxide", 49, 1300, False), ("dimethylformamide", 37, 2800, False), ("acetonitrile", 38, 5000, False))


@figure("p4-12-one-step-many-solvents", size=(FULL, 2.8), kind="graph",
        alt="Five points of the rate against the relative permittivity. Methanol at 33 and water at 78 lie at the bottom, at 1 and 7. Dimethylformamide at 37, "
            "acetonitrile at 38 and dimethyl sulfoxide at 49 lie at the top, between 1300 and 5000. There is no line through them.")
def solvents(c):
    page(c, FULL, 2.8)
    f = frame(c, (10, 90), (-0.5, 4.5), (1.7, 1.1, 12.7, 6.3))
    y, yl = tens(0, 4)
    f.axes(r"\varepsilon", r"k/k(\text{methanol})", "", "", xticks=(10, 20, 30, 40, 50, 60, 70, 80, 90), yticks=y, yticklabels=yl)
    for name, eps, k, holds in DATA:
        colour = HIDDEN if holds else FORWARD
        f.point(eps, math.log10(k), color=colour, r=3.0)
        c.text(tuple(f(eps, math.log10(k)) + ((-0.15, 0) if name == "dimethylformamide" else (0.15, 0))), name, pos="left" if name == "dimethylformamide" else "right", gap=1, size="footnotesize")
    c.text(tuple(f(56, 1.35)), "with O-H groups that hold the ion", pos="right", gap=0, color=HIDDEN, size="footnotesize")
    c.text(tuple(f(56, 3.75)), "without O-H groups", pos="right", gap=0, color=FORWARD, size="footnotesize")
