"""O1, Chapter 14, fig:map-disturb. The pair that is wanted at carbon meets the proton of the O-H group first."""

from _o1_14 import RIGHT, WRONG, bent, cross, page, state, step, way, words

from chb.figlib import FULL, figure

H = 2.9


@figure("o1-14-groups-that-disturb", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. Above, the plan: a red arrow goes from the pair of the propynide ion over the whole chain of "
            "3-bromopropan-1-ol to the carbon atom with bromine, and it has a cross. The same drawing shows what happens: the pair "
            "takes the hydrogen atom of the OH group, and the pair of the O-H line stays with oxygen. Below, the result: propyne "
            "and the alkoxide ion, with bromine still in its place.")
def disturb(c):
    page(c, FULL, H)
    m = step("propynide-and-bromopropanol")
    d, at = state(c, m, 1, 0.7, 5.0, bond=1.15)
    p, q = at(3), at(8)
    a, b = (p[0] + 0.15, p[1] + 0.45), (q[0], q[1] + 0.3)
    bent(c, a, b, 1.25, WRONG)
    words(c, 6.6, 6.95, "the plan", WRONG)
    cross(c, 8.0, 6.95)
    x = way(c, 0.8, 1.9, 0.9, RIGHT)
    state(c, m, 2, x + 0.4, 1.9, bond=1.05)
    words(c, 0.8, 0.5, "in the flask: the proton first", RIGHT, "right")
