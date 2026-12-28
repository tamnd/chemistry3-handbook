"""Q2, Chapter 5, fig:sad-how-far. Errors of computed barriers, and what they do to a rate at 25 °C."""
from _q2_05 import BAD, FULL, HYBRID, INK, STRUT, WAVE, bar, by_others, figure, lines, math, num, page

KCAL = 4.184
ROWS = ((-20.1, INK, "local density", "33 barriers with a", "large push on itself"), (-11.7, INK, "local density", "33 other barriers", ""),
        (-1.26, HYBRID, "KS-ωB97X-D4", "76 barriers", ""))     # shukla2023 and tsai2025, in kcal/mol


@figure("q2-05-how-far-to-trust", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Three bars to the left of a line at zero. Local density approximation, 33 barriers with a large push of the electron on itself: −84 kJ/mol. Local density, 33 other barriers: −49. The hybrid KS-omega-B97X-D4, 76 barriers: −5. A second scale below gives the factor by which the rate at 25 °C comes out too large: ten to the fifth at −28.5, ten to the tenth at −57, ten to the fifteenth at −86.")
def chart(c):
    page(c, FULL, 2.45)

    def x(e):
        return 12.9 + 0.088 * e

    decade = 8.314462618e-3 * 298.15 * math.log(10)
    for e in (-80, -60, -40, -20, 0):
        c.segment((x(e), 1.75), (x(e), 5.5), color="light" if e else INK, width=0.7 if e else 1.6)
        c.text((x(e), 5.85), STRUT + num(e, 0), gap=0, color="muted")
    for i, (mean, color, a, b, d) in enumerate(ROWS):
        y = 4.95 - 1.2 * i
        bar(c, x(KCAL * mean), y - 0.26, x(0), y + 0.26, color, k=0.6)
        by_others(c, (x(KCAL * mean), y), color, r=0.17)
        at = min(x(KCAL * mean), x(0)) - 0.25
        c.text((at, y), STRUT + num(KCAL * mean, 0), pos="left", gap=0, color=color)
        lines(c, 0.2, y + (0.42 if d else 0.2), a, b, *([d] if d else []), pos="right")
    c.segment((x(-90), 1.2), (x(0), 1.2), color=BAD, width=1.2)
    for n in (0, 5, 10, 15):
        c.segment((x(-n * decade), 1.1), (x(-n * decade), 1.32), color=BAD, width=1.4)
        c.text((x(-n * decade), 0.72), STRUT + (f"$10^{{{n}}}$" if n else "1"), gap=0, color=BAD)
    c.text((0.2, 1.2), STRUT + "rate at 25 °C", pos="right", gap=0, color=BAD)
    c.text((0.2, 0.72), STRUT + "too large by", pos="right", gap=0, color=BAD)
    c.text((0.2, 5.85), STRUT + "error, kJ/mol", pos="right", gap=0, color="muted")
    assert [round(KCAL * r[0], 1) for r in ROWS] == [-84.1, -49.0, -5.3] and round(decade, 3) == 5.708
