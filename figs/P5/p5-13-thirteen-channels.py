"""P5, Chapter 13, fig:sky-thirteen-strips. The heat light over the north of Russia as steps, with the curves of warm bodies."""

from _p5_13 import FULL, Frame, base, bodies, figure, page, say, says, side, steps, strips, warm

H = 2.75


@figure("p5-13-thirteen-channels", size=(FULL, H), kind="spectrum",
        alt="Thirteen steps between 540 and 1320 per centimetre and thin falling curves for warm bodies of 220, 240, 260 and 280 kelvin. The steps from 790 to 990 and the one at 1130 follow the curve for 280 kelvin. The steps from 625 to 700 reach only the curve between 220 and 240. The four steps on the left are hatched.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (430, 1360), (0, 400), (1.3, 0.95, 12.8, 6.1))
    steps(c, f, strips("land"))
    bodies(c, f, (220, 240, 260, 280), width=0.9, colour="ink")
    for T in (220, 240, 260, 280):
        say(c, *(f(430, warm(465, T)) + (0.05, 0.27 if T == 280 else 0.2)), f"{T} K", size="footnotesize", color="mutedtext")
    base(c, f, "wavenumber, cm⁻¹", range(500, 1301, 100))
    side(c, f, "", (0, 100, 200, 300, 400))
    say(c, 0.2, 6.65, "light for each cm⁻¹, mW/m²")
    says(c, 13.2, 6.65, "measured, hatched: calculated")
