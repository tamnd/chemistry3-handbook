"""P5, Chapter 13, fig:sky-check-cold. The strips over Canada, two of them with a letter."""

from _p5_13 import BITE, FULL, Frame, base, bodies, figure, page, say, says, side, steps, strips, warm

H = 2.7


@figure("p5-13-check-which-channel-is-cold", size=(FULL, H), kind="spectrum",
        alt="Thirteen steps between 540 and 1320 per centimetre over snow, and five curves for warm bodies from 210 to 250 kelvin. The step with the letter A, at 1131, is low, and it reaches the curves of 240 to 250 kelvin. The step with the letter B, at 641, is about twice as high, and it reaches only the curve of 210 kelvin.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (430, 1360), (0, 300), (1.3, 0.95, 12.8, 6.0))
    rows = strips("cold")
    a, b = rows[1], rows[9]
    assert round(a[3]) == 246 and round(b[3], 1) == 212.5 and round(b[2]) == 130
    steps(c, f, rows)
    bodies(c, f, (210, 220, 230, 240, 250), width=0.8, colour="ink")
    for T in (210, 230, 250):
        say(c, *(f(430, warm(465, T)) + (0.05, 0.19)), f"{T} K", size="footnotesize", color="mutedtext")
    for word, r in (("A", a), ("B", b)):
        c.text(f((r[0] + r[1]) / 2, r[2] * 0.5), word, color=BITE, size="large")
    base(c, f, "wavenumber, cm⁻¹", range(500, 1301, 100))
    side(c, f, "", (0, 100, 200, 300))
    say(c, 0.2, 6.5, "light for each cm⁻¹, mW/m²")
    says(c, 13.2, 6.5, "measured, hatched: calculated")
