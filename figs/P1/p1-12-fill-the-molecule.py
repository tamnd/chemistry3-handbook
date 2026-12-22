"""P1, Chapter 12, fig:mag-fill-the-molecule. The 2p levels of six molecules from B2 to Ne2."""

from _p1_12 import SIGN, ladder, molecule_levels, order

from chb.figlib import FULL, figure

NAMES = ("B", "C", "N", "O", "F", "Ne")
RESULT = ((1, 2), (2, 0), (3, 0), (2, 2), (1, 0), (0, 0))


@figure("p1-12-fill-the-molecule", size=(FULL, 2.3), kind="energy-profile",
        alt="Six small level diagrams for B2, C2, N2, O2, F2 and Ne2 with 2, 4, 6, 8, 10 and 12 electrons in the levels of "
            "the 2p orbitals. The orders are 1, 2, 3, 2, 1 and 0. Only B2 and O2 have two single electrons. From O2 on the "
            "sigma level lies below the pi levels.")
def fill_the_molecule(c):
    c.fixed = 1.0
    for i, name in enumerate(NAMES):
        x = 2.22 * i
        rows = ladder(2 * (i + 1), i < 3)
        molecule_levels(c, x, 0, rows, half=0.27, gap=0.12, k=1.15, size=0.42, names=False)
        if i in (0, 5):
            for n, y, k, _, _ in rows:
                w = 0.27 if k == 1 else 0.6
                c.label((x + (w if i else -w), 1.15 * y), SIGN[n], pos="right" if i else "left", gap=3,
                        size="footnotesize")
        c.label((x, 1.85), rf"\mathrm{{{name}_2}}", pos="above", gap=1)
        assert order(rows) == RESULT[i]
        c.text((x, -1.6), f"order {order(rows)[0]:.0f}", pos="below", gap=2)
        c.text((x, -2.05), "magnetic" if order(rows)[1] else " ", pos="below", gap=2)
    c.segment((5.55, -2.4), (5.55, 2.2), color="muted", width=0.5, dash="dotted")
