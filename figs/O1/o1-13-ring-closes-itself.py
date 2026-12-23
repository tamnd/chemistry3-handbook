"""O1, Chapter 13, fig:oxy-ring-closes. 4-Bromobutan-1-ol loses its proton and closes to a ring of five."""

from _o1_13 import lines, page, shape, state, step, way, words

from chb.figlib import FULL, figure

H = 1.6
M = step("bromobutanolate-closes")


@figure("o1-13-ring-closes-itself", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three pictures. 4-Bromobutan-1-ol as a chain. Then its ion, bent round: a lone pair of the oxygen atom goes to the carbon atom with bromine, and the bond to bromine "
            "breaks. Then oxolane, a ring of five atoms with one oxygen atom, and a bromide ion.")
def ring_closes(c):
    page(c, FULL, H)
    y = 2.35
    shape(c, "4-bromobutan-1-ol", 1.75, y, bond=0.62)
    x = way(c, 3.75, y, 1.15)
    lines(c, 4.32, y + 0.65, ["a base takes", "the proton"], "mutedtext")
    d, _ = state(c, M, 1, x + 0.35, y, bond=0.95)
    x = way(c, d.box[2] + 0.3, y, 0.8)
    e, _ = state(c, M, 2, x + 0.35, y, bond=0.95)
    words(c, 1.75, 0.45, "4-bromobutan-1-ol", "mutedtext")
    words(c, (d.box[0] + d.box[2]) / 2 - 0.3, 0.45, "its ion, bent round", "mutedtext")
    words(c, e.box[0] + 0.8, 0.45, "oxolane", "mutedtext")
    assert e.box[2] < 13.4, e.box
