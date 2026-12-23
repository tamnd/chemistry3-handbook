"""O1, Chapter 12, fig:rad-vitamin-e. A peroxyl radical takes the hydrogen atom of vitamin E."""

from _o1_12 import RIGHT, page, state, step, words

from chb.figlib import FULL, figure

H = 3.35


@figure("o1-12-vitamin-e-steps-in", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above, a peroxyl radical and the ring part of vitamin E, whose O-H group points to it, with three hooks. Below, the peroxide has the "
            "hydrogen, and the single electron is on the oxygen atom at the ring. This radical waits for a second one.")
def vitamin_e(c):
    page(c, FULL, H)
    m = step("peroxyl-radical-and-vitamin-e")
    state(c, m, 1, 0.5, 6.5, bond=0.86)
    c.path([(3.0, 4.75), (3.0, 3.85)], color="ink", width=0.8, arrow="->")
    state(c, m, 2, 0.5, 2.2, bond=0.86)
    words(c, 10.4, 7.45, "the ring part", pos="right")
    words(c, 10.4, 6.95, "of vitamin E", pos="right")
    words(c, 10.4, 3.2, "a quiet radical:", RIGHT, pos="right")
    words(c, 10.4, 2.7, "it waits for a", RIGHT, pos="right")
    c.label((10.4, 2.2), r"\mathrm{second\ ROO\,{\bullet}}", pos="right", gap=0, color=RIGHT)
    words(c, 1.4, 0.75, "a peroxide")
