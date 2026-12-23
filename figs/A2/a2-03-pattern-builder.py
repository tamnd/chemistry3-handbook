"""A2, Chapter 3, fig:twp-builder. The pattern of two chlorine atoms and one bromine atom, as a still picture of the moving figure."""

from _a2_03 import FULL, figure, halogen, halogens, mass, page


@figure("a2-03-pattern-builder", size=(FULL, 2.35), aspect="auto", kind="spectrum",
        alt="Two green balls and one dark ball stand on the left. On the right is their pattern in steps of two units: 62, "
            "100, 45 and 6.")
def pattern_builder(c):
    page(c, FULL, 2.35)
    for k, (a, y) in enumerate((("Cl", 4.35), ("Cl", 3.25), ("Br", 2.15))):
        halogen(c, 1.5, y, 0.42, a, words=a)
    c.arrow((2.6, 3.25), (3.7, 3.25), color="ink", width=1.6)
    hs = halogens(2, 1)
    s = mass(c, (4.3, 13.2, 1.35, 5.1), [(2 * k, h) for k, h in enumerate(hs)], -1.5, 7.5, (0, 2, 4, 6), width=9, mark=False, axis="units above the lightest ion")
    for k, h in enumerate(hs):
        s.name(2 * k, h / 100, f"{h:.1f}" if h < 99 else "100")
