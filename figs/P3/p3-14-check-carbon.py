"""P3, Chapter 14, fig:cou-check-carbon. An invented metal and the real line of carbon, for a question."""

from _p3_14 import COLOUR, FULL, crossing, draw_line, figure, gibbs, page, pl

W, H = 0.8 * FULL, 2.8


def metal(t):
    return -640 + 0.2025 * t


assert abs(crossing(metal, lambda t: gibbs("CO", t), 900, 1300) - 1100) < 3


@figure("p3-14-check-carbon", size=(W, H), kind="graph",
        alt="A graph of the Gibbs energy for 1 mole of oxygen from 400 to 1600 K. The line of an invented metal M rises from minus 559 to minus 316 kilojoules. The line of carbon to carbon monoxide falls from minus 292 to minus 503. They cross at about 1100 K.")
def check(c):
    page(c, W, H)
    f = pl.Frame(c, (400, 1600), (-600, -200), box=(1.6, 0.95, 9.0, 6.2))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(400, 1601, 200), yticks=range(-600, -199, 100), over=0.25)
    f.curve(metal, 400, 1600, color="#1D4ED8", width=2.2)
    draw_line(c, f, "CO", 400, 1600, width=2.2)
    c.text(f(1600, metal(1600)) + (0.05, 0), "M", pos="right", color="#1D4ED8")
    c.text(f(1600, gibbs("CO", 1600)) + (0.05, 0), "$\\mathrm{CO}$", pos="right", color=COLOUR["CO"])
