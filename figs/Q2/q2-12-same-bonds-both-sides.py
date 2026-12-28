"""Q2, Chapter 12, fig:err-same-bonds. A reaction on paper with the same bonds on both sides."""
from _q2_12 import FULL, INK, STRUT, figure, lines, middle, page, structure, table


@figure("q2-12-same-bonds-both-sides", size=(FULL, 3.2), kind="molecule-3d",
        alt="Methanol and ethane on the left of an arrow, ethanol and methane on the right. Below, a small table counts the bonds: one C-C, one C-O, one O-H and nine C-H on each side.")
def chart(c):
    page(c, FULL, 3.2)
    for n, x, s in (("methanol", 1.6, 0.62), ("ethane", 4.6, 0.62), ("ethanol", 8.75, 0.62), ("methane", 12.1, 0.62)):
        middle(c, structure(f"structures/{n}.yaml"), 100 if n == "methanol" else 20, 15, s, (x, 6.2))
        lines(c, x, 4.55, n)
    for x in (3.1, 10.75):
        c.text((x, 6.2), "+", gap=0)
    c.arrow((6.0, 6.2), (7.1, 6.2), color="ink", width=1.4)
    b = [["bonds", "C\u2013C", "C\u2013O", "O\u2013H", "C\u2013H"], ["left side", "1", "1", "1", "3 + 6 = 9"], ["right side", "1", "1", "1", "5 + 4 = 9"]]
    table(c, 2.0, 3.4, (2.8, 1.5, 1.5, 1.5, 2.4), b, h=0.85, lines_at=(2,))
