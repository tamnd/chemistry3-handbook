"""O1, Chapter 11, fig:cjg-two-places. Buta-1,3-diene takes a proton: one cation, drawn in two ways."""

from _o1_11 import page, state, step, way, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o1-11-charge-in-two-places", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Buta-1,3-diene takes the proton of hydrogen bromide at its end carbon. Then the cation: plus at the second carbon and a double bond "
            "between the third and the fourth; a double-headed arrow; the double bond between the second and the third, plus at the fourth.")
def places(c):
    page(c, FULL, H)
    m = step("butadiene-and-hydrogen-bromide")
    x = 0.35
    for k, text in enumerate(("a proton at the end", "plus at C-2", "plus at C-4"), 1):
        d, _ = state(c, m, k, x, 2.55, bond=1.0)
        words(c, (d.box[0] + d.box[2]) / 2, 0.45, text, "mutedtext")
        if k == 1:
            x = way(c, d.box[2] + 0.2, 2.2, 0.7) + 0.3
        elif k == 2:
            a = d.box[2] + 0.2
            c.arrow((a, 2.2), (a + 0.8, 2.2), color="ink", width=0.8, both=True)
            x = a + 1.05
