"""P5, Chapter 3, fig:rgd-check-length. Two combs of invented molecules, for the check question."""

from _p5_03 import FULL, Frame, base, comb, figure, page, say, says

H = 1.95


@figure("p5-03-check-read-the-length", size=(FULL, H), kind="graph",
        alt="Two combs on the same axis from 0 to 21 waves in a centimetre. The upper one, P, has five teeth at 4, 8, 12, 16 and 20. The lower one, Q, has ten teeth at 2, 4, 6 and so on up to 20.")
def draw(c):
    page(c, FULL, H)
    for k, (name, gap) in enumerate((("P", 4.0), ("Q", 2.0))):
        y = 3.15 - 2.0 * k
        f = Frame(c, (0, 21), (0, 1), (1.4, y, 12.6, y + 1.2))
        base(c, f, "place, cm⁻¹" if k else "", range(0, 21, 2), numbers=True)
        comb(c, f, [(gap * n, 1) for n in range(1, round(20 / gap) + 1)], width=2.2)
        say(c, 0.4, y + 0.6, name, size="large")
    says(c, 1.4, 0.4, "invented molecules", pos="right")
