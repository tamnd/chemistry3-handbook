"""O1, Chapter 13, fig:oxy-gives-and-takes. Ethanol gives a proton to a strong base, and takes one from a strong acid."""

from _o1_13 import IN, OUT, PKA, page, state, step, way, words
from chb.figlib import FULL, figure, molecules

H = 2.75
assert PKA["ammonia"][0] > PKA["ethanol"][0] + 15


@figure("o1-13-gives-and-takes", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two lines. In the first, an amide ion takes the hydrogen atom from the oxygen atom of ethanol, and ammonia and the ethoxide ion are there. In the "
            "second, a lone pair of ethanol takes a hydrogen atom from an oxonium ion, and ethanol with a plus sign on oxygen and water are there.")
def gives_and_takes(c):
    page(c, FULL, H)
    for y, name, words_, colour in ((5.15, "ethanol-and-amide", "ethanol gives", OUT), (1.55, "ethanol-and-oxonium", "ethanol takes", IN)):
        m = step(name)
        words(c, 0.2, y + 1.55, words_, colour, "right")
        d, _ = state(c, m, 1, 0.5, y, letters="all")
        x = d.box[2] + 0.45
        if m.states[0].then == "<=>":
            molecules.reaction_arrow(c, (x, y), "<=>", 0.9)
        else:
            way(c, x, y)
        state(c, m, 2, x + 1.4, y, letters="all")
    c.segment((0.2, 3.45), (13.2, 3.45), color="light", width=0.8)
