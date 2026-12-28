"""Q2, Chapter 2, fig:lev-gates. Three gates with fewer candidates and a higher price at each. The numbers are an example."""
from _q2_02 import FORCE, FULL, HYBRID, INK, STRUT, WAVE, bar, figure, lines, np, page


@figure("q2-02-cheap-first-dear-last", size=(FULL, 2.75), kind="drawing",
        alt="Points stream from the left through three gates. 2000 shapes reach the first gate, GFN2-xTB. 20 reach the second, a functional, and 3 reach the third, CCSD(T). Under the gates stand bars for the price of one "
            "shape: a thin one, a middle one and a high one.")
def gates(c):
    page(c, FULL, 2.75)
    rng = np.random.default_rng(3)
    for x0, x1, n, half in ((0.2, 3.2, 170, 1.35), (4.3, 7.0, 20, 0.95), (8.1, 10.4, 3, 0.5)):
        for a, b in zip(np.linspace(x0, x1, n), rng.uniform(-half, half, n), strict=True):
            c.point((a, 4.45 + b), color=INK, r=1.1 if n > 20 else 1.8)
    for x, colour, name, count, price in ((3.75, FORCE, "GFN2-xTB", "2000 shapes", 0.06), (7.55, HYBRID, "a functional", "20 shapes", 0.45), (10.95, WAVE, "CCSD(T)", "3 shapes", 1.35)):
        for sign in (1, -1):
            c.segment((x, 4.45 + sign * 0.28), (x, 4.45 + sign * 1.5), color=colour, width=3.0)
        c.text((x, 6.35), STRUT + name, color=colour)
        bar(c, x - 0.35, 0.65, x + 0.35, 0.65 + price, colour)
        c.text((x, 2.5), STRUT + count)
    c.arrow((11.4, 4.45), (12.9, 4.45), color=INK, width=1.4)
    lines(c, 12.2, 5.1, "answer")
    lines(c, 0.15, 1.25, "price of one", "shape", pos="right", color="muted")
    c.segment((2.6, 0.65), (12.2, 0.65), color="muted", width=0.8)
