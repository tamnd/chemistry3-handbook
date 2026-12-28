"""The four kinds of point defect, each in one layer of an ideal crystal."""

from _m2_vac import *

S = 0.66


@figure("m2-09-four-kinds", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four small layers. First: a layer of salt with one empty sodium place, a dashed ring. Second: a silver ion sits between the places, and its own place is empty. Third: a potassium ion on a sodium place. Fourth: a pattern of two metals A and B in which one A and one B have changed places.")
def kinds(c):
    page(c, FULL, 2.35)
    x0 = [0.65 + 3.4 * k for k in range(4)]
    names = ("empty place", "ion between places", "foreign ion", "changed places")
    layer(c, x0[0], 1.65, 4, 4, S, faults={(1, 1): None})
    layer(c, x0[1], 1.65, 4, 4, S, cation="Ag+", faults={(1, 1): None}, between={(1.5, 2.5): "Ag+"})
    at = layer(c, x0[2], 1.65, 4, 4, S, faults={(2, 2): "K+"})
    for i in range(4):
        for j in range(4):
            a = ((i + j) % 2 == 0) != ((i, j) in ((1, 2), (2, 2)))
            p = (x0[3] + S * i, 1.65 + S * j)
            c.circle(p, 0.43 * S, fill=tint(AMBER if a else TEAL, 0.62), color=AMBER if a else TEAL, width=0.9)
            c.text(p, "$\\mathrm{" + ("A" if a else "B") + "}$")
            if (i, j) in ((1, 2), (2, 2)):
                c.circle(p, 0.52 * S, color="ink", width=1.8)
    for x, t, (u, v) in zip(x0, names, (("salt", ""), ("silver chloride", ""), ("salt with", "potassium"), ("a crystal of", "two metals"))):
        words(c, x + 1.5 * S, 4.65, t)
        words(c, x + 1.5 * S, 0.8, u, colour="mutedtext")
        if v:
            words(c, x + 1.5 * S, 0.38, v, colour="mutedtext")
