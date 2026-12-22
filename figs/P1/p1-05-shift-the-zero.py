"""P1, Chapter 5, fig:lin-shift-the-zero. The levels 1, 2 and 3 of hydrogen and the free electron, with two choices of the
zero. The numbers of the levels change, the ways between them do not."""

from _p1_05 import E1, HC, level, line_h

from chb.figlib import WIDE, figure

UP, DOWN = level(3) - level(2), level(2) - level(1)
assert (round(UP, 2), round(DOWN, 2)) == (1.89, 10.20)
assert abs(HC / UP - line_h(2, 3)) < 0.05 and abs(HC / DOWN - line_h(1, 2)) < 0.01


@figure("p1-05-shift-the-zero", size=(WIDE, 2.7), kind="graph",
        alt="The same ladder of hydrogen twice. On the left the free electron has the energy zero, and the levels 3, 2 and 1 "
            "are at minus 1.51, minus 3.40 and minus 13.60 electronvolts. On the right the level 1 has the energy zero, "
            "and the others are at 10.20, 12.09 and 13.60. The arrow from 3 to 2 is 1.89 electronvolts long on both "
            "sides, and the arrow from 2 to 1 is 10.20 long on both sides.")
def shift_the_zero(c):
    k = 0.37
    for x0, zero, title, lift in ((1.7, 0.0, "zero at the top", -0.07), (7.4, -E1, "zero at the bottom", 0)):
        c.text((x0 + 1.5, k * E1 + 0.55 + lift), title, pos="above", gap=2)
        for name, e in (("1", level(1)), ("2", level(2)), ("3", level(3)), ("free", 0.0)):
            y = k * (e + E1)
            c.segment((x0, y), (x0 + 3.0, y), color="ink", width=1.4, dash="dashed" if name == "free" else "solid")
            v = e - zero
            c.text((x0, y), "0" if abs(v) < 1e-9 else f"{v:.2f}".replace("-", "−"), pos="left", gap=4, size="footnotesize")
            c.text((x0 + 3.0, y), name, pos="right", gap=4, size="footnotesize")
        for x, a, b in ((x0 + 0.7, 3, 2), (x0 + 0.7, 2, 1)):
            ya, yb = k * (level(a) + E1), k * (level(b) + E1)
            c.arrow((x, ya - 0.02), (x, yb + 0.04), color="accent", width=1.4)
            c.text((x, (ya + yb) / 2), f"{level(a) - level(b):.2f}", pos="right", gap=5, size="footnotesize", color="accent")
    c.text((0.2, -0.05), "eV", pos="below", gap=8, size="footnotesize")
