"""P5, Chapter 4, fig:shk-slope-strength. Four curves of a dipole against the length, and the band of each one."""

from _p5_04 import FULL, GREY, SHAKE, Frame, figure, page, say, says

H = 2.75


@figure("p5-04-slope-is-the-strength", size=(FULL, H), kind="graph",
        alt="Four small graphs side by side, each with a dipole against the length and a band under it. First a dipole with a small slope and a weak band. Then the same dipole with three times the slope and a band nine times as high. Then a line that is zero at rest and rises, with a strong band. Last a line that is zero everywhere, and no band.")
def draw(c):
    page(c, FULL, H)
    for k, (at, slope, one, two) in enumerate(((0.55, 0.22, "a dipole,", "small slope"), (0.55, 0.66, "the same dipole,", "large slope"),
                                               (0.0, 0.66, "no dipole,", "large slope"), (0.0, 0.0, "no dipole,", "no slope"))):
        x0 = 0.5 + 3.3 * k
        say(c, x0 + 1.25, 6.6, one, pos="center")
        say(c, x0 + 1.25, 6.18, two, pos="center")
        f = Frame(c, (-1, 1), (-0.8, 1.3), (x0, 3.2, x0 + 2.5, 5.7))
        c.arrow(f(-1, 0), f(1, 0) + (0.12, 0), width=0.8)
        c.arrow(f(-1, -0.8), f(-1, 1.3) + (0, 0.1), width=0.8)
        c.segment(f(0, -0.8), f(0, 1.2), color=GREY, width=0.7, dash="dotted")
        c.segment(f(-0.95, at - 0.95 * slope), f(0.95, at + 0.95 * slope), color=SHAKE, width=1.8)
        c.circle(f(0, at), 0.08, color="ink", width=0.5, fill="ink")
        g = Frame(c, (-1, 1), (0, 1), (x0, 1.25, x0 + 2.5, 2.75))
        c.segment(g(-1, 0), g(1, 0), width=0.9)
        h = (slope / 0.66) ** 2
        if h:
            c.path([g(-1 + 0.02 * j, h * 2.718281828 ** (-((-1 + 0.02 * j) / 0.16) ** 2)) for j in range(101)], color=SHAKE, width=1.6)
        else:
            say(c, *(g(0, 0.35)), "no band", pos="center", color=GREY)
    say(c, 0.5, 0.75, "above: dipole against length, below: band against wavenumber", color="mutedtext")
    says(c, 13.3, 0.25, "drawn, not measured")
