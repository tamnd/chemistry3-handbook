"""O1, Chapter 11, fig:cjg-same-side. Two ways to add two hydrogen atoms to hex-3-yne."""

from _o1_11 import FIRST, SECOND, centred, page, words

from chb.figlib import FULL, figure

H = 1.95


@figure("o1-11-same-side-or-other", size=(FULL, H), aspect="auto", kind="structure",
        alt="Hex-3-yne in the middle. An arrow to the left, hydrogen on a tired metal, leads to (Z)-hex-3-ene with both chains on one side. "
            "An arrow to the right, a metal dissolved in ammonia, leads to (E)-hex-3-ene with the chains on two sides.")
def sides(c):
    page(c, FULL, H)
    centred(c, "hex-3-yne", 6.73, 2.6)
    words(c, 6.73, 1.55, "hex-3-yne", "mutedtext")
    for x, q, name, text, colour, above in (
            (1.75, 3.35, "3z-hex-3-ene", "(Z)-hex-3-ene", FIRST, "same side"),
            (11.7, 10.1, "3e-hex-3-ene", "(E)-hex-3-ene", SECOND, "other side")):
        s = 1 if x > 6 else -1
        c.path([(6.73 + 1.85 * s, 2.6), (q, 2.6)], color=colour, width=1.0, arrow="->")
        words(c, (6.73 + 1.85 * s + q) / 2, 2.9, above, colour)
        centred(c, name, x, 2.6)
        words(c, x, 1.55, text, "mutedtext")
    words(c, 3.35, 0.45, "hydrogen gas on a tired metal", FIRST)
    words(c, 10.1, 0.45, "sodium metal in liquid ammonia", SECOND)
