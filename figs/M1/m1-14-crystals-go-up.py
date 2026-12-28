"""M1, Chapter 14: the crystalline share after 0 to 4 rounds."""

from _m1_14 import CRYSTAL, dot, graph, page, rounds, says, words

from chb.figlib import FULL, figure

H = 2.25


@figure("m1-14-crystals-go-up", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five points: the crystalline share in percent is 22.6 before the first round, then 25.3, 25.4, 26.1 and 29.4 after round 4. "
             "The axis begins at 20 percent.")
def crystals(c):
    page(c, FULL, H)
    f = graph(c, (-0.3, 4.3), (20, 32), (1.3, 1.25, 12.0, 4.7), (0, 1, 2, 3, 4), (20, 24, 28, 32), "rounds in the extruder", "crystalline share in percent, axis from 20")
    pts = [(r[0], r[4]) for r in rounds()]
    c.path([f(*p) for p in pts], color="muted", width=0.9, dash="dashed")
    for p in pts:
        dot(c, f(*p), "square", CRYSTAL)
        words(c, f(*p)[0] + 0.1, f(*p)[1] + 0.32, f"{p[1]:.1f}", CRYSTAL)
    says(c, 13.2, 0.3, "measured")
