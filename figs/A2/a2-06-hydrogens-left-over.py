"""A2, Chapter 6, fig:cnm-left-over. Linalool with the hydrogen atoms that DEPT counts on each carbon, and the account against the formula C10H18O."""

from _a2 import CARBON, page
from _a2_06 import draw, hsign, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import MARK

H = 2.45
ON = {1: 3, 2: 0, 3: 3, 4: 1, 5: 2, 6: 2, 7: 0, 8: 3, 10: 1, 11: 2}          # carbon atom of the record and its hydrogen atoms
BILL = ((1, 2, "2 CH", 2), (2, 3, "3 CH$_2$", 6), (3, 3, "3 CH$_3$", 9), (0, 2, "2 C", 0))
assert sum(ON.values()) == 17 == sum(q[3] for q in BILL)


@figure("a2-06-hydrogens-left-over", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: linalool with the number of hydrogen atoms, 0 to 3, on each of its ten carbon atoms. Right: the account. Two CH give 2, three CH2 give 6, three CH3 give 9, two C give 0, together 17. "
            "The formula has 18, and one is left, for the oxygen.")
def left_over(c):
    page(c, FULL, H)
    d = draw(c, "linalool", 3.6, 3.2, 1.1)
    assert all(d.mol.atoms[i - 1].h == h and d.mol.atoms[i - 1].symbol == "C" for i, h in ON.items())
    for i, h in ON.items():
        c.circle(d.atom(i), 0.23, color=CARBON, fill="white", width=1.0, layer=MARK)
        c.text(d.atom(i), rf"\strut {h}", color=CARBON, box=(0.2, 0.25))
    words(c, 3.6, 0.35, "numbers: hydrogen atoms on each carbon", "mutedtext")
    x = 8.3
    for k, (n, _, name, h) in enumerate(BILL):
        y = 5.55 - 0.55 * k
        hsign(c, x, y, n, 0.13)
        words(c, x + 0.4, y, name, pos="right", gap=0)
        words(c, x + 4.4, y, str(h), pos="left", gap=0)
    c.segment((x - 0.2, 3.52), (x + 4.5, 3.52), width=0.6)
    for y, name, n in ((3.15, "on carbon", "17"), (2.6, "in the formula", "18")):
        words(c, x - 0.15, y, name, pos="right", gap=0)
        words(c, x + 4.4, y, n, pos="left", gap=0)
    c.segment((x - 0.2, 2.22), (x + 4.5, 2.22), width=0.6)
    words(c, x - 0.15, 1.85, r"\textbf{left over: on oxygen}", pos="right", gap=0)
    words(c, x + 4.4, 1.85, r"\textbf{1}", pos="left", gap=0)
