"""P1, Chapter 9, fig:bon-electron-moves-over. The outer electrons of Na and Cl in boxes, before and after the jump."""

from _p1_09 import GIVE_CL, IONIZE_NA, JUMP, one

from chb.figlib import FULL, figure
from chb.figlib import elements as el

IN, OUT = el.role("heat in"), el.role("heat out")
U = 0.52                                                    # the side of a box


def boxes(c, x, y, name, held):
    """A subshell: one box for each entry of held, which is the number of electrons in it. Gives the place of the middle."""
    for i, n in enumerate(held):
        x0 = x + U * i
        c.polygon([(x0, y), (x0 + U, y), (x0 + U, y + U), (x0, y + U)], fill="white", width=0.9)
        for k in range(n):
            at, up = x0 + U * (0.5 if n == 1 and k == 0 else 0.33 + 0.34 * k), k == 0
            c.arrow((at, y + (0.07 if up else U - 0.07)), (at, y + (U - 0.07 if up else 0.07)), width=1.1)
    c.label((x + U * len(held) / 2, y), name, pos="below", gap=3, size="footnotesize")


@figure("p1-09-electron-moves-over", size=(FULL, 2.6), kind="orbital",
        alt="The outer electrons as arrows in boxes. Before: the sodium atom has six electrons in the three boxes of 2p "
            "and one in 3s; the chlorine atom has two in 3s and five in 3p. An arrow takes the 3s electron of sodium to "
            "the box of chlorine with a free place. After: the sodium ion has an empty 3s, and the chloride ion has six "
            "electrons in 3p. The atom costs 5.139 eV, chlorine gives 3.613 eV back, and 1.526 eV are missing.")
def electron_moves_over(c):
    for y, na, cl, s, p in ((2.3, r"\mathrm{Na}", r"\mathrm{Cl}", (1,), (2, 2, 1)),
                            (0.0, r"\mathrm{Na^+}", r"\mathrm{Cl^-}", (0,), (2, 2, 2))):
        c.label((-0.25, y + U / 2), na, pos="left", gap=2)
        boxes(c, 0.0, y, "2p", (2, 2, 2))
        boxes(c, 2.0, y, "3s", s)
        c.label((5.95, y + U / 2), cl, pos="left", gap=2)
        boxes(c, 6.2, y, "3s", (2,))
        boxes(c, 7.15, y, "3p", p)
    pts = [(2.26 + 6.15 * t, 2.95 + 0.95 * 4 * t * (1 - t) ** 1.0) for t in (k / 40 for k in range(41))]
    c.path(pts, color=IN, width=1.4, arrow="->")
    c.text((5.3, 3.92), "one electron moves over", pos="above", color=IN, gap=2)
    c.text((0.0, 1.32), f"leaving Na costs {IONIZE_NA:.3f} eV", pos="right", color=IN, gap=0)
    c.text((6.2, 1.32), f"Cl gives {GIVE_CL:.3f} eV back", pos="right", color=OUT, gap=0)
    c.text((4.5, -0.85), f"still to pay: {IONIZE_NA - GIVE_CL:.3f} eV, or {one(JUMP)} kJ/mol", pos="center")
