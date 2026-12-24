"""O2, Chapter 2, fig:add-acid-route. Ethanal takes up water with the help of an oxonium ion. The arrows are those of the record."""

from _o2_02 import CENTRE, FULL, NEW, TRAFFIC, corner, figure, move, page, record, ring, say, sign, st, word

M = record("ethanal-acid-water")
H = 3.2


@figure("o2-02-acid-route", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four states in two rows with the word acid in the corner. The oxygen atom of ethanal takes a proton from an oxonium ion. Then a lone pair of "
            "water goes to the carbon atom and the second line of C=O goes to oxygen: move A. Then a second water molecule takes a proton away. The hydrate and "
            "an oxonium ion are left. Each field says: whole charge +1.")
def acid_route(c):
    page(c, FULL, H)
    ya, yb = 6.35, 2.35
    _, p = st(c, M, 1, 0.5, ya, bond=0.8, left=True)
    _, q = st(c, M, 2, 6.6, ya, bond=0.8, left=True)
    _, r = st(c, M, 3, 1.9, yb, bond=0.8, left=True)
    _, s = st(c, M, 4, 8.35, yb, bond=0.8, left=True)
    ring(c, p(5), TRAFFIC, 0.22)
    ring(c, q(5), TRAFFIC, 0.22)
    ring(c, q(2), CENTRE, 0.2)
    ring(c, r(10), TRAFFIC, 0.22)
    ring(c, s(10), TRAFFIC, 0.22)
    for f in (q, r, s):
        ring(c, f(9), NEW, 0.3)
    sign(c, 5.35, ya, "<=>")
    say(c, 5.35, ya - 0.5, "a proton", "goes on", colour="mutedtext")
    sign(c, 11.2, ya, "<=>")
    move(c, "A", 11.2, ya + 0.6)
    say(c, 11.2, ya - 0.5, "add")
    sign(c, 7.15, yb, "<=>")
    say(c, 7.15, yb - 0.5, "a proton", "goes off", colour="mutedtext")
    for x, y in ((2.2, 4.35), (8.0, 4.35), (3.6, 0.3), (10.0, 0.3)):
        say(c, x, y, "whole charge +1", colour="mutedtext")
    corner(c, 13.4, 8.05, "acid")
