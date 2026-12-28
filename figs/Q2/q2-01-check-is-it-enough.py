"""Q2, Chapter 1, fig:pln-is-it-enough. Three gaps with their bands."""
from _q2_01 import FULL, HYBRID, INK, STRUT, bar, figure, page


@figure("q2-01-check-is-it-enough", size=(FULL, 2.1), kind="graph",
        alt="Three number lines from minus 15 to 20 kilojoules per mole with a dashed line at zero. A: gap 10, band from 6 to 14. B: gap 3, band from minus 2 to 8. C: gap minus 7, band from minus 10 to minus 4.")
def enough(c):
    page(c, FULL, 2.1)
    def X(v):
        return 3.4 + (v + 15) * 9.6 / 35
    for i, (key, gap, e) in enumerate((("A", 10, 4), ("B", 3, 5), ("C", -7, 3))):
        y = 4.75 - 1.35 * i
        c.text((0.4, y), STRUT + key, color=HYBRID)
        c.text((0.85, y), STRUT + f"{gap} ± {e}".replace("-", "−"), pos="right", gap=0)
        c.segment((X(-15), y), (X(20), y), color="ink", width=1.0)
        bar(c, X(gap - e), y - 0.27, X(gap + e), y + 0.27, HYBRID, k=0.7)
        c.segment((X(gap), y - 0.36), (X(gap), y + 0.36), color=HYBRID, width=2.2)
    c.segment((X(0), 1.5), (X(0), 5.2), color=INK, width=1.0, dash="dashed")
    for v in range(-15, 21, 5):
        c.text((X(v), 1.2), STRUT + str(v).replace("-", "−"))
    c.text((X(2.5), 0.55), STRUT + "gap in kJ/mol", color="muted")
