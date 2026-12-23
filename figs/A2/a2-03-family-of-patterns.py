"""A2, Chapter 3, fig:twp-family. Twelve patterns in a grid: bromine atoms to the right, chlorine atoms down."""

from _a2_03 import FULL, GREY, STRUT, figure, halogens, page, small


@figure("a2-03-family-of-patterns", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="A grid with three columns for no, one and two bromine atoms and four rows for no to three chlorine atoms. Each "
            "field has the pattern with the heights above the bars. The first field has a single bar of 100. Chlorine three "
            "has 100, 96, 31 and 3, and bromine one has 100 and 97.")
def family_of_patterns(c):
    page(c, FULL, 3.55)
    left, wide, high = 1.55, 3.95, 2.0
    for b in range(3):
        c.text((left + wide * (b + 0.5), 8.72), STRUT + ("no Br" if b == 0 else "Br" if b == 1 else "Br$_2$"), size="large")
    for a in range(4):
        y = 8.35 - high * (a + 1)
        c.text((0.7, y + 0.9), STRUT + ("no Cl" if a == 0 else "Cl" if a == 1 else f"Cl$_{a}$"), size="large")
        for b in range(3):
            x = left + wide * b
            c.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], color=GREY, width=0.6, fill="white")
            hs = halogens(a, b)
            s = small(c, (x + 0.15, x + wide - 0.15, y + 0.22, y + 1.4), hs, room=1.0 + (5 - a - b) * 0.9, width=5)
            for k, h in enumerate(hs):
                c.text((s.x(2 * k), s.y(h / 100) + 0.24), STRUT + (f"{h:.0f}" if h >= 0.95 else f"{h:.1f}"), size="footnotesize")
