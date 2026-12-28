"""Q2, Chapter 11, fig:chg-wall. The electrostatic potential on the wall of three molecules, one scale."""

from _q2_11 import FULL, SMALL, colour_bar, look, page, wall_at, words

from chb.figlib import figure


@figure("q2-11-colour-on-the-wall", size=(FULL, 2.35), kind="three-views",
        alt="Three rounded molecules with colours, water, methanol and formaldehyde. Each has a red side at the oxygen atom. Water and methanol have a strong blue place "
            "at the hydrogen atom that sits on oxygen. One colour scale under them.")
def fig(c):
    page(c, FULL, 2.35)
    top = 160
    for name, x, frame in (("water", 2.0, look(20, 15, ((0, 1, 0), (0, 0, -1), (-1, 0, 0)))), ("methanol", 6.6, look(15, 12)), ("formaldehyde", 11.4, look(15, 12))):
        low, high = wall_at(c, name, (x, 3.6), 0.78, frame, top)
        words(c, x, 1.55, name)
        words(c, x, 1.12, rf"$-{-low:.0f}$ to {high:.0f}", size=SMALL)
    colour_bar(c, 4.2, 0.48, 5.0, top)
    words(c, 9.45, 0.6, "kJ/mol", pos="right", size=SMALL)
