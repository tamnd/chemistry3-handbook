"""O1, Chapter 4, fig:psh-check-fault. Five drawings for the check question: one is right."""

from _o1_04 import bent, lone, page, state, step, words

from chb.figlib import FULL, figure

H = 3.05


@figure("o1-04-check-find-the-fault", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Five drawings. A: water and hydrogen chloride with one arrow, from oxygen to hydrogen. B: ammonia and the "
            "oxonium ion, one arrow from nitrogen to a hydrogen atom and one from the line of this atom back to the same "
            "atom. C: a row of an oxygen atom with a minus sign, CH and CH2, one arrow from a lone pair to the place between "
            "oxygen and carbon and one from the double bond to the last carbon atom. D: the ammonium ion and a hydroxide ion "
            "with an arrow from oxygen to nitrogen. E: a carbon atom with three groups and chlorine, an arrow from the line "
            "to chlorine, then the ion of carbon with a plus sign and chlorine with no sign.")
def check_find_the_fault(c):
    page(c, FULL, H)
    for t, x, y in zip("ABCDE", (0.35, 5.0, 9.6, 0.35, 7.2), (7.4, 7.4, 7.4, 3.35, 3.35), strict=True):
        words(c, x, y, t, "accent")
    c.segment((0.2, 3.85), (13.2, 3.85), color="light", width=0.8)
    m = step("hydrogen-chloride-and-water")
    d, at = state(c, m, 1, 0.5, 5.8, bond=0.85, arrows=False)
    bent(c, lone(d, m, 1, 2, at(4)) + [0.08, 0.05], at(4) + [-0.2, 0.08], 0.3)
    m = step("ammonia-and-oxonium")
    d, at = state(c, m, 1, 5.1, 5.8, bond=0.75, arrows=False)
    bent(c, lone(d, m, 1, 2, at(5)) + [0.08, 0.05], at(5) + [-0.2, 0.08], 0.3)
    bent(c, (at(5) + at(6)) / 2 + [0, -0.06], at(5) + [0.02, -0.26], 0.35)
    state(c, step("ethenolate-two-drawings"), 1, 9.8, 5.8, bond=1.25, letters=(2, 3))
    m = step("ammonia-and-water")
    d, at = state(c, m, 2, 0.6, 1.75, bond=0.95, arrows=False)
    bent(c, lone(d, m, 2, 6, at(2)) + [-0.06, 0.08], at(2) + [0.2, -0.2], 0.5)
    m = step("tertiary-chloride-opens")
    d, at = state(c, m, 1, 7.5, 1.75, bond=0.85)
    c.path([(d.box[2] + 0.25, 1.75), (d.box[2] + 0.95, 1.75)], color="ink", width=0.8, arrow="->")
    c.label((d.box[2] + 1.1, 1.75), r"\mathrm{(CH_3)_3C^+\;+\;Cl}", pos="right")
