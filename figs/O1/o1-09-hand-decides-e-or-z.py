"""O1, Chapter 9, fig:eli-hand-decides. The forms (2S,3R) and (2S,3S) of 2-bromo-2,3-diphenylbutane with H opposite to Br, and their alkenes."""

from _o1_09 import arrow, circle, page, put_sk, words

from chb.figlib import FULL, figure


@figure("o1-09-hand-decides-e-or-z", size=(FULL, 2.0), kind="structure",
        alt="Two Newman circles with Br up and H down. In front Ph is on the right and the methyl group on the left. In the form 2S,3R the back phenyl group is on the "
            "left, and the arrow leads to the E alkene. In the form 2S,3S it is on the right, and the arrow leads to the Z alkene.")
def hand(c):
    page(c, FULL, 2.0)
    for x, back, alkene, form, name in ((1.75, ("H", "Ph", "CH3"), "2e-2-3-diphenylbut-2-ene", "E", "(2\\emph{S},3\\emph{R})"),
                                        (8.55, ("H", "CH3", "Ph"), "2z-2-3-diphenylbut-2-ene", "Z", "(2\\emph{S},3\\emph{S})")):
        circle(c, (x, 2.85), ("Br", "Ph", "CH3"), back, 180, r=0.55, reach=1.25)
        arrow(c, (x + 1.7, 2.85), (x + 2.4, 2.85))
        put_sk(c, alkene, x + 2.5, 2.85, 0.43)
        words(c, x, 0.4, name)
        words(c, x + 3.5, 0.4, r"\emph{%s}" % form)
