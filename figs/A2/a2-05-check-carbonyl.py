"""A2, Chapter 5, fig:ifr-check-carbonyl. Four invented windows with one valley each, and four molecules in another order. The pairs stand in the solutions."""

from _a2_05 import FULL, WIDTH, Curve, benzene, formula, invented, page, text

from chb.figlib import figure

H = 3.1
R = 0.866
WINDOWS = (1685, 1775, 1650, 1735)


@figure("a2-05-check-carbonyl", size=(FULL, H), kind="spectrum",
        alt="Four windows from 1850 to 1600 with one valley each, at 1685, 1775, 1650 and 1735. Below stand four formulas: A, an ester with two short chains. B, an amide with two methyl groups on the nitrogen. C, a ring of four carbon atoms with a C=O. D, a ketone on a benzene ring.")
def windows(c):
    page(c, FULL, H)
    step, w = 3.32, 2.95
    for k, v in enumerate(WINDOWS):
        a = 0.3 + step * k
        s = Curve(c, (a, a + w, 4.2, 6.9), invented([(v, 0.8, 24)], 1850, 1600), 1850, 1600, (1800, 1700, 1600), scale=(0.12, 1.0))
        for t in (1850, 1750, 1650):
            c.tick((s.x(t), 4.2), (0, 1), length=3)
        text(c, a + 0.25, 7.35, str(k + 1), size="normalsize")
    text(c, WIDTH / 2, 3.2, "wavenumber in cm$^{-1}$", size="small")
    y, u = 1.35, 0.6
    ketone = [(-R, 0), (0, 0.5), (0, 1.5, "O", 0.3)]
    m = [0.3 + step * k + w / 2 for k in range(4)]
    formula(c, (m[0] - 0.55, y), [*ketone, (R, 0, "O", 0.3), (2 * R, 0.5), (3 * R, 0)], [(0, 1), (1, 2, 2), (1, 3), (3, 4), (4, 5)], unit=u)
    formula(c, (m[1] - 0.25, y), [*ketone, (R, 0, "N", 0.3), (2 * R, 0.5), (R, -1)], [(0, 1), (1, 2, 2), (1, 3), (3, 4), (3, 5)], unit=u)
    h = 0.7071
    formula(c, (m[2], y - 0.1), [(0, h), (h, 0), (0, -h), (-h, 0), (0, h + 1, "O", 0.3)], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4, 2)], unit=u)
    benzene(c, (m[3] - 0.5, y - 0.1), unit=u)
    formula(c, (m[3] - 0.5, y - 0.1), [(R, 0.5), (2 * R, 1.0), (2 * R, 2.0, "O", 0.3), (3 * R, 0.5)], [(0, 1), (1, 2, 2), (1, 3)], unit=u)
    for x, letter in zip(m, "ABCD", strict=True):
        text(c, x - 1.35, 2.3, letter, size="normalsize")
