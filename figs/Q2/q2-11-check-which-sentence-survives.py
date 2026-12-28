"""Q2, Chapter 11, fig:chg-check-sentences. Six sentences about water, some of which depend on the choice of the orbitals."""

from _q2_11 import FULL, GREY, page, rect, words

from chb.figlib import figure


@figure("q2-11-check-which-sentence-survives", size=(FULL, 2.3), kind="drawing",
        alt="Six cards. 1: the dipole moment is 1.86 debye. 2: two electrons sit in this lobe. 3: the two lone pairs are alike. 4: the cloud is the same before and behind "
            "the plane of the atoms. 5: the first electron costs 12.6 electronvolt. 6: one orbital lies across the plane, on oxygen only.")
def fig(c):
    page(c, FULL, 2.3)
    say = ("The dipole moment is 1.86 D.", "Two electrons sit in this lobe.", "The two lone pairs are alike.", "The cloud is the same in front of the plane of the atoms and behind it.",
           "The first electron costs 12.6 eV.", "One orbital lies across the plane, on the oxygen atom only.")
    for i, s in enumerate(say):
        y = 4.95 - 0.95 * i
        rect(c, 0.15, y, 13.3, y + 0.76, color=GREY, width=0.8)
        rect(c, 0.15, y, 0.95, y + 0.76, color=GREY, fill=GREY, k=0.8, width=0.8)
        words(c, 0.55, y + 0.38, str(i + 1))
        words(c, 1.15, y + 0.38, s, pos="right", gap=0)
