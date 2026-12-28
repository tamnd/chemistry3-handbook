"""Q2, Chapter 11, fig:chg-check-rule. Four people who need a charge."""

from _q2_11 import FULL, GREY, page, rect, tint, words

from chb.figlib import figure


@figure("q2-11-check-which-rule", size=(FULL, 2.1), kind="drawing",
        alt="Four cards. A: I build a force field for a liquid. B: I compare the oxygen atom in forty alcohols, all with one large set. C: I want the dipole moment of my "
            "molecule. D: I repeat a paper that shares by halves in a small set.")
def fig(c):
    page(c, FULL, 2.1)
    say = (("A", ("I build a force field", "for a liquid.")), ("B", ("I compare one atom in forty", "molecules, in one large set.")),
           ("C", ("I want the dipole moment", "of my molecule.")), ("D", ("I repeat an old paper: shares", "by halves, a small set.")))
    for i, (n, s) in enumerate(say):
        x, y = 0.15 + 6.75 * (i % 2), 2.85 - 2.6 * (i // 2)
        rect(c, x, y, x + 6.4, y + 2.2, color=GREY, width=0.9)
        c.circle((x + 0.75, y + 1.1), 0.42, color=GREY, width=0.9, fill=tint(GREY, 0.85))
        words(c, x + 0.75, y + 1.1, n)
        for j, line in enumerate(s):
            words(c, x + 1.4, y + 1.36 - 0.55 * j, line, pos="right", gap=0)
