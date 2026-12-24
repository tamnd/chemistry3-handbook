"""O2, Chapter 13, fig:sug-two-sides. α-Glucose and β-glucose as flat rings and as chairs."""

from _o2_13 import ALPHA, BETA, Chair, Flat, heading, page, panel, say

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-13-two-sides-of-c1", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, α-glucose as a flat ring and as a chair: the OH of carbon 1, in brown, points down. Right, β-glucose in the same two drawings: the OH of carbon 1, in blue, points up in the flat ring and outward in the chair. All other groups are the same.")
def sides(c):
    page(c, FULL, H)
    for x, form, colour, words in ((3.4, "a", ALPHA, "α: the OH of carbon 1 is down"), (10.05, "b", BETA, "β: the OH of carbon 1 is up")):
        panel(c, x - 3.25, 0.1, x + 3.25, 6.85)
        heading(c, x, 6.4, words, colour)
        Flat(c, x, 4.65, "glc", form, 1.0, colours={1: colour})
        Chair(c, x, 1.85, "glc", form, 1.0, colours={1: colour})
    say(c, 3.4, 0.33, "upright in the chair")
    say(c, 10.05, 0.33, "outward in the chair")
