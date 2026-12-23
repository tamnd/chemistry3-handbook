"""P3, Chapter 9, fig:ice-skate-account. The pressure under a skate and the pressure that ice of -5 degrees needs to melt."""

from _p3_09 import HEAT, ICE, SOLID, STEEL, WORK, melting, page, physics, rect, words

from chb.figlib import FULL, figure


@figure("p3-09-skate-account", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Left: a blade on ice with an arrow down. Right: two bars on one scale, a tiny one of 0.92 megapascals for the skater and a long one of 60 for the melting of ice at minus 5 degrees.")
def skate(c):
    page(c, FULL, 2.3)
    there, need = 75 * 9.81 / 8.0e-4 / 1e6, melting(268.15) / 1e6
    assert round(there, 2) == 0.92 and round(need / there) == 65, (there, need)
    rect(c, 0.2, 0.5, 3.6, 2.0, SOLID, ICE, 0.8)
    c.path([(0.4, 2.35), (0.7, 2.02), (3.2, 2.02), (3.5, 2.35), (3.3, 2.75), (0.5, 2.75)], closed=True, fill=STEEL, color="ink", width=1.0)
    c.arrow((1.9, 4.6), (1.9, 2.85), color=WORK, width=2.4)
    words(c, 1.9, 5.0, "75 kg on 8 cm²", WORK)
    words(c, 1.9, 1.25, "ice, −5 °C", ICE)
    f = physics.Frame(c, (0, 65), (0, 2), box=(4.7, 1.25, 13.0, 4.9))
    f.axes("", "", "", "", xticks=(0, 20, 40, 60), yticks=(), over=0.0)
    words(c, 8.85, 0.4, "pressure in MPa", "mutedtext")
    for y, v, col, name in ((1.35, there, WORK, "0.92 MPa is there"), (0.4, need, HEAT, "60 MPa would be needed")):
        p, q = f(0, y - 0.25), f(v, y + 0.25)
        rect(c, p[0], p[1], q[0], q[1], col, None)
        words(c, p[0] + 0.25, q[1] + 0.32, name, col, pos="right")
