"""A2, Chapter 3, fig:twp-summary. Eight patterns to remember: one to four chlorine atoms, one to three bromine atoms, and one of each."""

from _a2_03 import FULL, GREY, STRUT, figure, halogens, page, small


@figure("a2-03-summary-patterns", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Eight fields with patterns and their heights. Cl: 100, 32. Cl2: 100, 64, 10. Cl3: 100, 96, 31, 3. Cl4: 78, 100, "
            "48, 10, 1. Br: 100, 97. Br2: 51, 100, 49. Br3: 34, 100, 97, 32. BrCl: 77, 100, 24.")
def summary_patterns(c):
    page(c, FULL, 2.9)
    for k, (words, a, b) in enumerate((("Cl", 1, 0), ("Cl$_2$", 2, 0), ("Cl$_3$", 3, 0), ("Cl$_4$", 4, 0), ("Br", 0, 1), ("Br$_2$", 0, 2), ("Br$_3$", 0, 3), ("BrCl", 1, 1))):
        x, y = 0.05 + 3.36 * (k % 4), 3.75 - 3.6 * (k // 4)
        c.rounded_rect(x, y, x + 3.2, y + 3.45, 0.12, color=GREY, width=0.7, fill="white")
        c.text((x + 0.2, y + 3.05), STRUT + words, pos="right", gap=0, size="large")
        hs = halogens(a, b)
        s = small(c, (x + 0.15, x + 3.05, y + 0.3, y + 2.35), hs, room=1.0 + 0.75 * (5 - len(hs)), width=6)
        for j, h in enumerate(hs):
            c.text((s.x(2 * j), s.y(h / 100) + 0.24), STRUT + f"{h:.0f}", size="footnotesize")
