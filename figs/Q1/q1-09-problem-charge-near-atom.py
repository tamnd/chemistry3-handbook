"""Q1, Chapter 9, fig:nud-problem-charge. A positive ion and an argon atom whose cloud leans toward it."""

from _q1_09 import FIELD, GREY, INK, KINETIC, MOST, lean, page, text, tint

from chb.figlib import figure

H = 2.1


@figure("q1-09-problem-charge-near-atom", size=(MOST, H), kind="particles",
        alt="Left a small ball with a plus sign, right a larger atom at the distance R. The cloud of the atom has moved toward the ion: its near side has a minus sign and its far side a plus sign. An arrow of the field points from the ion to the atom.")
def charge(c):
    page(c, MOST, H)
    y = 3.0
    c.circle((1.6, y), 0.55, n=60, color=KINETIC, width=1.0, fill=tint(KINETIC, 0.8))
    text(c, 1.6, y, "$+$", INK)
    lean(c, 8.6, y, 1.25, 0.28, 180)
    c.arrow((2.6, y), (5.9, y), color=FIELD, width=1.8)
    text(c, 4.25, y, "field", INK, "above", gap=4)
    for x in (1.6, 8.6):
        c.segment((x, 0.85), (x, y - (0.6 if x < 3 else 0.12)), color=GREY, width=0.6, dash="dotted")
    c.path([(1.65, 1.0), (8.55, 1.0)], color=INK, width=0.9, arrow="<->")
    text(c, 5.1, 1.0, "$R$", INK, "below", gap=3)
    text(c, 1.6, 4.55, "ion")
    text(c, 8.6, 4.75, "argon")
