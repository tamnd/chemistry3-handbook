"""O1, Chapter 4, fig:psh-error-atoms. One arrow, a wrong reading of it and the right one."""

from _o1_04 import RIGHT, WRONG, cross, hook, page, ring, state, step, words

from chb.figlib import FULL, figure

H = 2.0


@figure("o1-04-error-arrow-shows-atoms", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two fields with the same step: ammonia and an oxonium ion, with two curved arrows. On the left, with "
            "a cross, a dashed grey arrow takes the nitrogen atom to the hydrogen atom, and the words are: "
            "nitrogen goes to H. On the right, with a check mark, the lone pair has a ring, and a dashed grey "
            "arrow under it takes the hydrogen atom to nitrogen. The words are: a pair goes to H, and the proton "
            "goes to N.")
def error_arrow_shows_atoms(c):
    page(c, FULL, H)
    m = step("ammonia-and-oxonium")
    c.segment((6.75, 0.3), (6.75, 4.8), color="light", width=0.8)
    for x, right in ((0.5, False), (7.25, True)):
        d, at = state(c, m, 1, x, 2.75, bond=0.95)
        n, h = at(2), at(5)
        if right:
            hook(c, x - 0.05, 4.6)
            c.path([(h[0], h[1] - 0.95), (n[0], n[1] - 0.95)], color="muted", width=1.1, arrow="->", dash="dashed")
            words(c, x + 2.7, 0.95, "a pair goes to H,", RIGHT)
            words(c, x + 2.7, 0.5, "and the proton goes to N", RIGHT)
        else:
            cross(c, x, 4.6)
            c.path([(n[0], n[1] - 0.95), (h[0], h[1] - 0.95)], color=WRONG, width=1.1, arrow="->", dash="dashed")
            words(c, x + 2.7, 0.95, "the nitrogen atom", WRONG)
            words(c, x + 2.7, 0.5, "goes to H", WRONG)
