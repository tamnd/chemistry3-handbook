"""O1, Chapter 12, fig:rad-even-and-uneven. One bond, two ways to break."""

from _o1_12 import page, state, step, way, words

from chb.figlib import FULL, figure

H = 1.9


@figure("o1-12-even-and-uneven", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows with hydrogen chloride. Above, two hooks leave the bond, one to H and one to Cl: a hydrogen atom and a chlorine atom, "
            "with one single electron each. Below, one full arrow goes from the bond to Cl: a hydrogen ion with a plus and a chloride "
            "ion with a minus and four pairs.")
def even_and_uneven(c):
    page(c, FULL, H)
    for name, y, a, b in (("evenly", 3.7, "even: two hooks", "two radicals"), ("unevenly", 1.1, "uneven: one full arrow", "two ions")):
        m = step("hydrogen-chloride-breaks-" + name)
        d, _ = state(c, m, 1, 4.1, y, bond=1.25)
        x = way(c, d.box[2] + 0.5, y)
        e, _ = state(c, m, 2, x + 0.5, y, bond=1.25)
        words(c, 0.4, y, a, pos="right")
        words(c, 11.0, y, b, pos="right")
    c.segment((0.2, 2.4), (13.2, 2.4), color="light", width=0.8)
