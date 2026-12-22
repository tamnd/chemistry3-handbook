"""F1, Chapter 3, fig:bal-charge-row. Aluminium and copper ions: with one of each the atoms fit and the charge does not."""

from _f1_03 import COPPER, GREEN, RED, excess, table

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

AL, CU = "#9AA3AE", "#C77B4A"
A = table(COPPER, ("Al", "Cu", "q"))
CASES = ((1, 1), (2, 3))


@figure("f1-03-charge-row", size=(FULL, 2.2), kind="particles",
        alt="Two attempts. One aluminium atom and one copper ion with two plus charges give one aluminium ion with three plus and one copper atom: the "
            "atoms fit, but the charge goes from 2 to 3. Two aluminium atoms and three copper ions give two aluminium ions and three copper atoms: "
            "the charge is 6 before and 6 after.")
def charge_row(c):
    def ball(p, word, q, col):
        c.circle(p, 0.55, fill=tint(col, 0.35), color="ink", width=0.8)
        c.label(p, rf"\mathrm{{{word}}}" + (f"^{{{q}+}}" if q else ""), pos="center", size="footnotesize")
    for k, (a, b) in enumerate(CASES):
        x0 = 10.9 * k
        e = excess(A, (-a, -b, a, b))
        assert e == [0, 0, 3 * a - 2 * b]
        for side in (0, 1):
            x = x0 + 0.6 + 5.2 * side
            for i in range(a):
                ball((x, 3.6 - 1.5 * i), "Al", 3 * side, AL)
            for i in range(b):
                ball((x + 2.1, 3.6 - 1.5 * i), "Cu", 2 * (1 - side), CU)
            q = 3 * a if side else 2 * b
            c.label((x + 1.05, -0.9), rf"\text{{charge }}{q}", pos="center", color=RED if e[2] else GREEN)
        c.arrow((x0 + 3.7, 2.1), (x0 + 4.8, 2.1), width=1.1)
        c.text((x0 + 4.2, 5.2), ("the atoms fit, the charge does not", "both fit")[k], pos="center")
        assert all(ch.atoms_of(s) for s in COPPER)
    c.segment((9.55, -1.2), (9.55, 5.5), color="light", width=0.8)
    c.view(-0.4, 20.3, -1.4, 5.7)
