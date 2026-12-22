"""F1, Chapter 2, fig:lgs-two-rulers. Hydrogen ions at pH 1 to 7 on a ruler of amounts and on a ruler of factors."""

from _f1_02 import BLUE, GREEN, RED, ruler

from chb.figlib import FULL, figure

LONG = 18.0


@figure("f1-02-two-rulers", size=(FULL, 1.95), kind="graph",
        alt="Two rulers for the hydrogen ions of seven solutions with pH 1 to 7. On the first, from 0 to 0.10 mol per litre, pH 1 "
            "stands at the end, pH 2 at a tenth of the way, and pH 3 to 7 lie at the zero. On the second, from ten to the minus 7 "
            "to ten to the minus 1, the seven marks have equal distances.")
def two_rulers(c):
    y = 4.6
    c.segment((0, y), (LONG, y), color=BLUE, width=1.0)
    for i in range(11):
        c.tick((LONG * i / 10, y), (0, 1), length=5 if i % 2 == 0 else 3, color=BLUE, width=0.9)
        if i % 2 == 0:
            c.label((LONG * i / 10, y), f"{i / 100:.2f}" if i else "0", pos="below", size="footnotesize", gap=5, tick=True)
    c.points([(LONG * 10.0 ** -ph / 0.1, y) for ph in range(1, 8)], color=RED, r=2.6)
    c.text((LONG, y), "pH 1", pos="above", gap=5)
    c.text((LONG * 0.1, y), "pH 2", pos="above", gap=5)
    c.text((-0.2, y + 0.98), "pH 3 to 7", pos="center", gap=0)
    c.text((-1.6, y), "(a)", pos="left", gap=0)
    c.text((LONG, y - 1.35), "mol/L", pos="left", gap=-8)
    at = ruler(c, 0, 0.6, LONG / 6, -7, -1, color=GREEN)
    for ph in range(1, 8):
        c.points([(at(10.0 ** -ph), 0.6)], color=RED, r=2.6)
        c.text((at(10.0 ** -ph), 0.6), f"pH {ph}", pos="above", gap=5)
    c.text((-1.6, 0.6), "(b)", pos="left", gap=0)
    c.text((LONG, 0.6 - 1.45), "mol/L", pos="left", gap=-8)
