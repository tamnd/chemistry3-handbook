"""F1, Chapter 2, fig:lgs-mean-of-ph. Equal volumes of pH 3 and pH 5 on a ruler of amounts and on a ruler of factors."""

from _f1_02 import BLUE, GREEN, MIX, RED, lg, ruler

from chb.figlib import FULL, figure


@figure("f1-02-mean-of-ph", size=(FULL, 2.2), kind="graph",
        alt="Two rulers. On the upper one, the hydrogen ions in micromoles per litre from 0 to 1,000, pH 5 stands at 10, pH 3 at 1,000 and the "
            "mixture at 505, in the middle. On the lower ruler, of pH from 5 to 3, the mixture stands at 3.30, near pH 3, and the middle is pH 4.")
def mean_of_ph(c):
    x0, wide = 4.6, 14.0
    y = 6.0
    c.text((0, y), "ions, µmol/L", pos="right", gap=0, color=BLUE)
    c.segment((x0, y), (x0 + wide, y), color=BLUE, width=1.0)
    for k in range(0, 1001, 100):
        c.tick((x0 + wide * k / 1000, y), (0, 1), length=5 if k % 500 == 0 else 3, color=BLUE, width=0.8)
        if k % 500 == 0:
            c.label((x0 + wide * k / 1000, y), "1{,}000" if k == 1000 else str(k), pos="below", size="footnotesize", gap=5, tick=True)
    z = 1.6
    c.text((0, z), "pH", pos="right", gap=0, color=GREEN)
    at = ruler(c, x0, z, wide / 2, -5, -3, color=GREEN, names=("5", "4", "3"))
    mixed = 1e6 * MIX
    assert round(mixed) == 505 and round(-lg(MIX), 2) == 3.30
    up = {1e-5: x0 + wide * 0.01, 1e-3: x0 + wide, MIX: x0 + wide * mixed / 1000}
    for v, x in up.items():
        colour = RED if v == MIX else "ink"
        c.points([(x, y), (at(v), z)], color=colour, r=3.4)
    c.text((up[1e-5], y), "pH 5", pos="above", gap=6)
    c.text((up[1e-3], y), "pH 3", pos="above", gap=6)
    c.text((up[MIX], y), "the mixture", pos="above", gap=6, color=RED)
    c.text((at(MIX), z), "the mixture, pH 3.30", pos="above", gap=6, color=RED)
    c.segment((at(1e-4), z + 0.35), (at(1e-4), z + 1.0), color="muted", width=0.9)
    c.text((at(1e-4), z + 1.0), "the middle of this ruler", pos="above", gap=2)
