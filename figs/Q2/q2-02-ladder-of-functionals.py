"""Q2, Chapter 2, fig:lev-ladder. The ladder of Perdew and Schmidt with our four recipes."""
from _q2_02 import FULL, HF, HYBRID, INK, SLOPE, STRUT, figure, page


@figure("q2-02-ladder-of-functionals", size=(FULL * 0.95, 3.2), kind="drawing",
        alt="A ladder with five rungs. On the ground stands HF without correlation. The rungs from the bottom: the density, with LDA; its slope, with PBE; the motion in the orbitals, without one of ours; "
            "exchange from HF, with B3LYP and wB97X-V; the empty levels, without one of ours. A dashed line at the top is the exact answer.")
def ladder(c):
    page(c, FULL * 0.95, 3.2)
    for x in (5.3, 7.5):
        c.segment((x, 0.85), (x, 6.9), color=INK, width=1.8)
    c.segment((1.0, 0.85), (11.8, 0.85), color="muted", width=1.2)
    c.text((6.4, 0.42), STRUT + "HF, no correlation", color=HF)
    c.segment((1.0, 7.25), (11.8, 7.25), color="muted", width=1.0, dash="dashed")
    c.text((6.4, 7.65), STRUT + "the exact answer")
    rungs = (("the density", "LDA", SLOPE), ("and its slope", "PBE", SLOPE), ("and the motion in the orbitals", "", INK), ("and exchange from HF", "B3LYP, ωB97X-V", HYBRID), ("and the empty levels", "", INK))
    for i, (sees, ours, colour) in enumerate(rungs):
        y = 1.9 + 1.12 * i
        c.segment((5.3, y), (7.5, y), color=colour if ours else "muted", width=1.8)
        c.text((5.1, y), STRUT + sees, pos="left", gap=0)
        c.text((7.7, y), STRUT + (ours or "(none of ours)"), pos="right", gap=0, color=colour if ours else "muted")
