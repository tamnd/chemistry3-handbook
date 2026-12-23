"""Q1, Chapter 3, fig:ope-travelling-wave, the still picture of interactive/travelling-wave: the two parts of a wave of 1 eV and its flat square."""

from _q1_03 import HBAR2, IMAG, INK, PLANCK, REAL, SQUARE, W95, frame, math, page, text, under

from chb.figlib import figure

H = 2.4
ENERGY, TIME = 1.0, 0.0
K = math.sqrt(ENERGY / HBAR2)
assert (round(K, 2), round(2 * math.pi / K, 3), round(PLANCK / ENERGY, 2)) == (5.12, 1.226, 4.14)


@figure("q1-03-travelling-wave", size=(W95, H), kind="graph",
        alt="Two graphs over a line of 3 nanometres. In the upper one a full and a dashed wave of equal height run side by side, the dashed one a quarter of a wavelength ahead, to the right. In the lower one the square is a flat line at 1.")
def travelling(c):
    page(c, W95, H)
    f = frame(c, (0, 3), (-1.15, 1.15), (0.9, 2.85, 9.9, 5.5))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3), xticklabels=[""] * 4, yticks=(-1, 0, 1), over=0.2, xat=0)
    f.curve(lambda x: math.cos(K * x), 0, 3, color=REAL, width=1.8)
    f.curve(lambda x: math.sin(K * x), 0, 3, color=IMAG, width=1.6, dash="dashed")
    g = frame(c, (0, 3), (0, 1.5), (0.9, 1.0, 9.9, 2.3))
    g.axes("x", "", r"\mathrm{nm}", "", xticks=(0, 1, 2, 3), yticks=(0, 1), over=0.2)
    under(c, g, lambda x: 1.0, 0, 3)
    g.curve(lambda x: 1.0, 0, 3, color=SQUARE, width=1.8)
    text(c, 10.45, 5.2, "full: real part", REAL, "right", gap=0)
    text(c, 10.45, 4.75, "dashed:", IMAG, "right", gap=0)
    text(c, 10.45, 4.35, "imaginary part", IMAG, "right", gap=0)
    text(c, 10.45, 2.15, "the square", SQUARE, "right", gap=0)
    c.arrow((4.6, 5.85), (6.6, 5.85), color=INK, width=1.1)
    text(c, 4.45, 5.85, "1 eV", INK, "left", gap=0)
