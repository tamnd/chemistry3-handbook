"""A2, Chapter 3, fig:twp-check-many. Four computed patterns, each with one kind of halogen, for a question."""

from _a2_03 import FULL, STRUT, figure, halogens, mass, page


@figure("a2-03-check-how-many", size=(FULL, 2.1), aspect="auto", kind="spectrum",
        alt="Four groups of bars, two units apart. A has 100, 64 and 10. B has 100, 96, 31 and 3. C has 100 and 97. D has 34, "
            "100, 97 and 32.")
def check_how_many(c):
    page(c, FULL, 2.1)
    for k, (letter, a, b) in enumerate((("A", 2, 0), ("B", 3, 0), ("C", 0, 1), ("D", 0, 3))):
        x0 = 0.15 + 3.38 * k
        mass(c, (x0, x0 + 2.95, 1.35, 4.45), [(2 * j, h) for j, h in enumerate(halogens(a, b))], -1, 7, (0, 2, 4, 6), width=6, mark=False, axis="")
        c.text((x0 + 0.25, 4.95), STRUT + r"\textbf{" + letter + "}", size="large")
    c.text((6.73, 0.4), STRUT + "units above the lightest ion")
