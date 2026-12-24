"""O2, Chapter 5, fig:acy-high-pass. A protein link and its pieces: the end is lower, and the pass between them is high."""

import math

from _o2_05 import PLACES, general, lines, np, page, words

from chb.figlib import BACK, FULL, figure

H = 2.9


@figure("o2-05-stable-and-downhill", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="An energy profile. It starts at a level with the link R-CO-NH-R and water, rises over a high pass and ends at a level a little lower, with the pieces R-COOH and "
            "R-NH2. The step down is marked with 8 to 16 kilojoules per mole. The top is marked: high pass, drawn for the eye. A dashed lower curve is the way "
            "with an enzyme.")
def high_pass(c):
    page(c, FULL, H)
    a, top, low, b = 2.55, 6.35, 3.9, 1.95
    xs = (3.2, 6.6, 10.0)
    c.path([(0.4, 0.75), (13.0, 0.75)], width=0.6, arrow="->", layer=BACK)
    c.path([(0.4, 0.75), (0.4, 6.7)], width=0.6, arrow="->", layer=BACK)
    words(c, 0.6, 6.75, "$G$", pos="right")
    for t, ink, dash, w in ((top, "accent", "solid", 1.6), (low, "muted", "dashed", 1.0)):
        pts = [(xs[0] - 0.9, a)] if dash == "solid" else []
        for p, q, u0, u1 in ((a, t, xs[0], xs[1]), (t, b, xs[1], xs[2])):
            for u in np.linspace(0, 1, 50):
                pts.append((u0 + u * (u1 - u0), p + (q - p) * (1 - math.cos(math.pi * u)) / 2))
        if dash == "solid":
            pts.append((xs[2] + 0.9, b))
        c.curve(pts, color=ink, dash=dash, width=w)
    general(c, "[CH3:1][C:2](=[O:3])[NH:4][CH3:5]", PLACES, 0.75, 3.7, {1: "R", 5: "R"}, bond=0.68)
    words(c, 1.75, 2.2, "the link, and water")
    general(c, "[CH3:1][C:2](=[O:3])[OH:4]", PLACES, 9.35, 3.3, {1: "R"}, bond=0.68)
    words(c, 11.35, 3.1, "+")
    words(c, 12.2, 3.1, r"$\mathrm{H_2N{-}R}$")
    words(c, 9.7, 1.5, "the pieces")
    c.path([(xs[0] - 0.9, a), (13.0, a)], color="muted", width=0.5, dash="dashed", layer=BACK)
    c.path([(12.75, a), (12.75, b)], color="#B45309", width=1.2, arrow="->")
    c.path([(xs[2] + 0.9, b), (13.0, b)], color="muted", width=0.5, dash="dashed", layer=BACK)
    words(c, 13.4, 1.35, "8 to 16 kJ/mol", "#B45309", "left")
    lines(c, 7.6, 6.45, ("the high pass, drawn for the eye",), pos="right")
    words(c, 6.6, 3.2, "with an enzyme", "muted")
