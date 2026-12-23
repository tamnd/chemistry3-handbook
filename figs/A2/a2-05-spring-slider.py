"""A2, Chapter 5, fig:ifr-spring-slider. The still picture of the moving figure: C=O with 1200 N/m."""

from _a2_05 import FULL, INFRARED, WIDTH, ball, page, pencil, reduced, spring, text

from chb.figlib import figure

H = 2.2
V = pencil(1200, reduced("C", "O"))
assert round(V) == 1724


@figure("a2-05-spring-slider", size=(FULL, H), kind="drawing",
        alt="A ball C and a ball O with a spring of 1200 newtons per metre between them. Below, an axis of wavenumbers from 4000 to 600 with a mark at 1724.")
def slider(c):
    page(c, FULL, H)
    y, a, b = 4.1, 4.4, 9.0
    spring(c, a, b, y, 1200, coils=9)
    ball(c, a, y, "C", 0.5)
    ball(c, b, y, "O", 0.56)
    text(c, (a + b) / 2, y + 0.45, "1200 N/m", size="small")
    text(c, a, y - 0.8, "12.000 u", size="small")
    text(c, b, y - 0.8, "15.995 u", size="small")
    x = lambda v: 0.5 + (4000 - v) / 3400 * (WIDTH - 1.0)
    c.segment((x(4000), 1.2), (x(600), 1.2), width=0.7)
    for t in (4000, 3000, 2000, 1000):
        c.tick((x(t), 1.2), (0, 1), length=5)
        text(c, x(t), 1.2, str(t), pos="below", gap=4)
    text(c, WIDTH / 2, 0.32, "wavenumber in cm$^{-1}$", size="small")
    c.arrow((x(V), 2.15), (x(V), 1.25), color=INFRARED, width=2.0)
    text(c, x(V), 2.35, "1724", color=INFRARED, size="small")
