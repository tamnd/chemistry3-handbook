"""P5, Chapter 4, fig:shk-heavy. The steps of O-H and of O-D on the axis of the wavelength, and the strip of visible light."""

from _p5_04 import (
    FULL,
    GREY,
    SHAKE,
    TURN,
    Frame,
    across,
    figure,
    line,
    page,
    say,
    says,
    visible,
)

H = 2.35
W0, X0, SMALLER = 3608.0, 52.5, 0.728          # the two constants of O-H from the five bands of water, and the factor for O-D


@figure("p5-04-heavy-water-is-clear", size=(FULL, H), kind="spectrum",
        alt="Two rows of lines over one axis of the wavelength from 400 to 1500 nanometres. A strip of colours marks the visible light from 400 to 750. In the row O-H the lines for 6, 5 and 4 steps stand at 514, 607 and 747, inside the strip. In the row O-D the lines for 5, 4 and 3 steps stand at 813, 1005 and 1325, outside. Only 7 and 6 steps, at 594 and 685, stand inside.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (400, 1500), (0, 5), (1.5, 1.3, 12.9, 5.4))
    for nm in range(400, 750, 5):
        a, b = f(nm, 0), f(nm + 5.6, 0)
        c.polygon([(a[0], a[1]), (b[0], a[1]), (b[0], a[1] + 0.26), (a[0], a[1] + 0.26)], color=visible(nm + 2), width=0, fill=visible(nm + 2))
    across(c, f, (400, 600, 800, 1000, 1200, 1400), "wavelength, nm")
    c.segment(f(750, 0), f(750, 5), color=GREY, width=0.8, dash="dotted")
    say(c, *(f(575, 5) + (0, 0.2)), "visible", pos="center", color="mutedtext")
    say(c, *(f(1100, 5) + (0, 0.2)), "infrared", pos="center", color="mutedtext")
    for low, name, k, steps, colour, dash in ((2.85, "O-H", 1.0, (3, 4, 5, 6), SHAKE, "solid"), (0.6, "O-D", SMALLER, (3, 4, 5, 6, 7), TURN, "dashed")):
        say(c, 0.15, f(400, low + 0.7)[1], name, size="normalsize", color=colour)
        c.segment(f(400, low), f(1500, low), color="light", width=0.8)
        for n in steps:
            nm = 1e7 / line(W0 * k, X0 * k * k, n)
            c.segment(f(nm, low), f(nm, low + 1.3), color=colour, width=2.0, dash=dash)
            left = -0.42 if round(nm) == 747 else 0
            say(c, *(f(nm, low + 1.3) + (left, 0.24)), f"{n}: {nm:.0f}", pos="center")
    assert [round(1e7 / line(W0, X0, n)) for n in (3, 4, 5, 6)] == [981, 747, 607, 514]
    says(c, 6.6, 0.25, "calculated")
