"""O1, Chapter 4, fig:psh-water-both. Water gives a pair to an acid, and gives a proton to a base."""

from _o1 import both
from _o1_04 import page, state, step, way, words

from chb.figlib import FULL, figure

H = 2.65


@figure("o1-04-water-gives-and-takes", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. First: water gives a lone pair to the hydrogen atom of hydrogen chloride, and the oxonium ion and "
            "chloride are formed. Second: the lone pair of ammonia takes a hydrogen atom of water, and the ammonium ion and "
            "hydroxide are formed, with the sign of a balance.")
def water_gives_and_takes(c):
    page(c, FULL, H)
    for name, y, say in (("hydrogen-chloride-and-water", 4.65, "water gives a pair"), ("ammonia-and-water", 1.35, "water gives a proton")):
        m = step(name)
        d, _ = state(c, m, 1, 0.4, y, bond=0.95)
        if m.states[0].then == "<=>":
            both(c, (d.box[2] + 0.4, y), 0.9)
            x = d.box[2] + 1.3
        else:
            x = way(c, d.box[2] + 0.4, y)
        state(c, m, 2, x + 0.4, y, bond=0.95)
        words(c, 9.9, y + 1.3, say, "accent")
    c.segment((0.2, 3.05), (13.2, 3.05), color="light", width=0.8)
