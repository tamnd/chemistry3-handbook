"""O2, Chapter 1, fig:mov-line. Seven compounds in the order of their readiness for move A."""

from _o2 import CENTRE, page
from _o2_01 import acyl, say

from chb.figlib import FULL, figure

H = 2.1
SEVEN = ((("Cl", "Cl"), "R", ("Cl pulls",)), (("H", "C"), "H", ("only H",)), (("H", "C"), "R", ("one alkyl", "group")), (("R", "C"), "R", ("two alkyl", "groups")),
         (("OR", "O"), "R", ("O pushes",)), (("NH_2", "N"), "R", ("N pushes", "more")), (("O^-", "O"), "R", ("a whole", "minus")))


@figure("o2-01-readiness-line", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A long arrow from ready on the left to patient on the right. On it stand seven compounds: an acyl chloride with R, methanal, an aldehyde, a ketone, an ester, an amide and a carboxylate ion. "
            "Under each one is its reason: Cl pulls, only H, one alkyl group, two alkyl groups, O pushes, N pushes more, a whole minus. A bracket joins the first two.")
def line(c):
    page(c, FULL, H)
    for k, (right, left, words) in enumerate(SEVEN):
        x = 1.05 + 1.9 * k
        acyl(c, x, 3.5, right=right, left=left, bond=0.66)
        c.circle((x, 2.35), 0.09, color=None, fill=CENTRE)
        for j, s in enumerate(words):
            say(c, x, 1.75 - 0.42 * j, s)
    c.arrow((0.25, 2.35), (13.3, 2.35), color=CENTRE, width=1.2)
    say(c, 0.25, 0.45, r"\textbf{ready}", CENTRE, "right")
    say(c, 13.3, 0.45, r"\textbf{patient}", CENTRE, "left")
    c.path([(1.05, 4.75), (1.05, 4.9), (2.95, 4.9), (2.95, 4.75)], color="mutedtext", width=0.8)
    say(c, 3.1, 4.9, "the order of these two is open", "mutedtext", "right")
