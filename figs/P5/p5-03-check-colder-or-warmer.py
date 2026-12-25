"""P5, Chapter 3, fig:rgd-check-temperature. Carbon monoxide at 150 K and at 40 K, for the check question."""

from _p5_03 import CO_B, CO_D, FULL, Frame, base, comb, figure, page, say, says, turning_lines

H = 2.35


@figure("p5-03-check-colder-or-warmer", size=(FULL, H), kind="graph",
        alt="Two combs of carbon monoxide with the same places from 0 to 82 waves in a centimetre. In comb A the teeth grow up to the ninth and fall slowly. In comb B they grow up to the fifth and are gone after the twelfth.")
def draw(c):
    page(c, FULL, H)
    for k, (name, T) in enumerate((("A", 150.0), ("B", 40.0))):
        y = 3.75 - 2.65 * k
        f = Frame(c, (0, 82), (0, 1), (1.4, y, 12.7, y + 1.7))
        base(c, f, "place, cm⁻¹" if k else "", range(0, 81, 10))
        comb(c, f, [(p, s) for _, p, s in turning_lines(CO_B, T, CO_D) if s > 0.004 and p < 82], width=2.0)
        say(c, 0.4, y + 0.9, name, size="large")
    says(c, 1.4, 0.35, "calculated", pos="right")
