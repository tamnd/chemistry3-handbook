"""O2, Chapter 2, fig:add-base-route. Ethanal takes up water with the help of a hydroxide ion. The arrows are those of the record."""

from _o2_02 import CENTRE, FULL, NEW, TRAFFIC, corner, figure, move, page, record, ring, say, sign, st, word

M = record("hydroxide-and-ethanal")
H = 2.15


@figure("o2-02-base-route", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three states with the word base in the corner. First the lone pair of a hydroxide ion goes to the carbon atom of ethanal and the second line of C=O "
            "goes to oxygen: move A. Then the negative oxygen atom takes a proton from a water molecule. This proton has a grey ring. At the end the hydrate and a "
            "hydroxide ion are there. The oxygen atom that came in has a blue ring in all three states.")
def base_route(c):
    page(c, FULL, H)
    y = 2.7
    a, p = st(c, M, 1, 0.15, y, bond=0.8, left=True)
    b, q = st(c, M, 2, 4.25, y, bond=0.8, left=True)
    d, r = st(c, M, 3, 9.25, y, bond=0.8, left=True)
    for f, dx in ((p, -0.14), (q, 0.14), (r, 0.14)):
        ring(c, (f(4)[0] + dx, f(4)[1]), NEW, 0.4)
    for f in (q, r):
        ring(c, f(5), TRAFFIC, 0.22)
    ring(c, p(2), CENTRE, 0.2)
    sign(c, 3.6, y, "<=>")
    move(c, "A", 3.6, y + 0.6)
    say(c, 3.6, y - 0.5, "add")
    sign(c, 8.5, y, "<=>")
    say(c, 8.5, y - 0.5, "a proton", "moves", colour="mutedtext")
    say(c, 2.05, 0.4, "a hydroxide ion comes in")
    say(c, 11.3, 0.4, "a hydroxide ion goes out")
    corner(c, 13.4, 5.4, "base")
