"""O1, Chapter 4, fig:psh-long-arrow. An arrow that jumps over an atom, and the two short ones that do the work."""

from _o1_04 import WRONG, bent, cross, hook, lone, page, ring, state, step, words

from chb.figlib import FULL, figure

H = 1.9


@figure("o1-04-long-arrow-refused", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The ion with an oxygen atom, a CH group and a CH2 group in a row, twice. Left, with a tick: one arrow from a "
            "lone pair of oxygen to the place between oxygen and carbon, and one from the double bond to the last carbon "
            "atom. Right, with a cross: one long arrow from oxygen over the middle carbon atom to the last one, with the "
            "words: 10 electrons at the last C.")
def long_arrow_refused(c):
    page(c, FULL, H)
    m = step("ethenolate-two-drawings")
    hook(c, 0.7, 4.3)
    d, at = state(c, m, 1, 1.4, 2.7, bond=1.6, letters=(2, 3))
    words(c, 3.3, 0.6, "each arrow ends beside its tail")
    c.segment((6.75, 0.3), (6.75, 4.6), color="light", width=0.8)
    cross(c, 7.3, 4.3)
    d, at = state(c, m, 1, 8.0, 2.7, bond=1.6, letters=(2, 3), arrows=False)
    bent(c, lone(d, m, 1, 1, at(1) + [0.2, 1]) + [0.05, 0.1], at(3) + [-0.05, 0.3], 0.55, WRONG, width=1.1)
    ring(c, at(3) + [0.12, 0], 0.5, WRONG, dash="dashed")
    words(c, 10.0, 0.6, "10 electrons at the last C", WRONG)
