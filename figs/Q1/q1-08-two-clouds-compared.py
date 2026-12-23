"""Q1, Chapter 8, fig:hli-two-clouds-compared. The chance for each picometre of distance, for zeta = 2 and for the best cloud."""

from _q1_08 import BOHR, GREY, INK, MOST, SQUARE, frame, page, radial, text, under

from chb.figlib import figure

H = 2.7
BEST = 1.6875


def chance(zeta):
    """In percent for each picometre."""
    return lambda r: 100 * radial(r / BOHR, zeta) / BOHR


@figure("q1-08-two-clouds-compared", size=(MOST, H), kind="graph",
        alt="Two hills against the distance from the nucleus, 0 to 150 picometres. The hill for zeta equals 2 is narrower and higher, with its top at 26.5 picometres. The hill for zeta equals 1.69 is lower and wider, with its top at 31.4 picometres.")
def hills(c):
    page(c, MOST, H)
    f = frame(c, (0, 150), (0, 2.2), (1.15, 0.95, 10.8, 6.05))
    f.axes("r", r"\mathrm{chance\ for\ each\ pm}", "pm", r"\%", xticks=(0, 25, 50, 75, 100, 125, 150), yticks=(0, 0.5, 1, 1.5, 2), over=0.3)
    under(c, f, chance(BEST), 0, 150)
    f.curve(chance(2), 0, 150, color=GREY, width=1.6, dash="dashed")
    f.curve(chance(BEST), 0, 150, color=SQUARE, width=2.0)
    for z, top, col, pos, gap in ((2, 26.5, GREY, "above right", 3), (BEST, 31.4, SQUARE, "right", 16)):
        assert round(BOHR / z, 1) == top
        c.point(f(top, chance(z)(top)), r=2.4, color=col)
    text(c, *f(29, 2.08), r"$\zeta = 2$: 26.5 pm", INK, "right", gap=3)
    text(c, *f(44, 1.62), r"$\zeta = 1.69$: 31.4 pm", SQUARE, "right", gap=3)
