"""Q1, Chapter 11, fig:pic-check-terms. Two electrons at two atoms, or at three."""

from _q1_11 import NARROW, ball, electron, figure, molecule, page, proton, text

H = 1.75


@figure("q1-11-check-terms", size=(NARROW, H), kind="drawing",
        alt="Four pictures. a, two atoms with both electrons at the left one. b, two atoms with one electron at each. c, two atoms with both electrons at the right one. d, three atoms in a row with one electron at the left one, one at the right one and none at the middle one.")
def terms(c):
    page(c, NARROW, H)
    y = 2.6
    for x, name, left, right in ((1.45, "a", (1, 2), ()), (4.4, "b", (1,), (2,)), (7.35, "c", (), (1, 2))):
        molecule(c, x, y, 1.28, 0.62, left, right)
        text(c, x, 0.65, f"({name})", size="small")
    x = 10.85
    for t, name, e in ((-1, "A", 1), (0, "B", None), (1, "C", 2)):
        px = x + 1.28 * t
        ball(c, px, y, 0.62)
        proton(c, px, y, 0.12)
        if e:
            electron(c, px + 0.34 * t, y, e, 0.17)
        text(c, px, y - 0.62, name, pos="below", gap=2)
    text(c, x, 0.65, "(d)", size="small")
