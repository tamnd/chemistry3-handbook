"""O2, Chapter 5, fig:acy-salt. Ammonia and acetic acid: the hope above, and what comes below."""

from _o2_05 import IN, PLACES, TRAFFIC, WRONG, bent, cross, general, page, panel, state, step, words

from chb.figlib import FULL, figure

M = step("ammonia-and-ethanoic-acid")
H = 2.95


@figure("o2-05-amine-and-acid-make-a-salt", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above, with a red cross: ammonia and acetic acid, with a pale arrow from the nitrogen atom to the carbon atom of C=O, and the word hoped for. Below: the lone pair "
            "of ammonia takes the proton of the acid. An acetate ion and an ammonium ion are left. Under them: no pair any more, and no room for a guest.")
def salt(c):
    page(c, FULL, H)
    panel(c, 0.1, 4.25, 13.36, 7.35, "muted", 0.96)
    words(c, 0.4, 6.95, "what one hopes for", "muted", "right")
    _, at = general(c, "[CH3:1][C:2](=[O:3])[OH:4]", PLACES, 5.2, 5.6, bond=0.8, letters=(1,))
    n = (3.6, 5.95)
    words(c, *n, r"$\mathrm{H_3N}$", IN)
    p = at(2)
    bent(c, (n[0] + 0.45, n[1] + 0.1), (p[0] - 0.12, p[1] + 0.16), 0.3, "muted")
    cross(c, 9.2, 5.65, 0.2)
    words(c, 9.7, 5.65, "the proton is faster", WRONG, "right")
    panel(c, 0.1, 0.1, 13.36, 4.05, "accent", 0.96)
    words(c, 0.4, 3.65, "what comes", "accent", "right")
    for k, x in ((1, 0.6), (2, 7.9)):
        _, at = state(c, M, k, x, 2.2, bond=0.74, arrows=k == 1)
    c.path([(6.2, 2.1), (7.2, 2.1)], width=1.2, arrow="->")
    words(c, 6.7, 2.5, r"$\mathrm{H^+}$", TRAFFIC)
    words(c, 13.1, 0.5, "no room for a guest, and no lone pair any more", "muted", "left")
