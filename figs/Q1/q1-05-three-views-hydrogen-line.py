"""Q1, Chapter 5, fig:hat-three-views-hydrogen-line. The red line: a lamp behind a slit and a grating, the clouds before and after on one scale, two levels."""

from _q1_05 import A0, FULL, INK, KINETIC, LIGHT, SQUARE, TOTAL, cut, psi, text

from chb.figlib import figure
from chb.figlib.particles import three_views

COLOURS = "real"
H = 2.35
K = 2.1 / 20                                                      # cm of the panel for one bohr


@figure("q1-05-three-views-hydrogen-line", size=(FULL, H), kind="three-views", panels=3,
        alt="Three views. What you see: a glowing pink tube and a black strip with one red line. What the particles do: a wide cloud of two halves with a pale ring around the nucleus turns into a smaller round cloud. What the symbols say: an "
            "arrow from the level 3 at minus 1.51 to the level 2 at minus 3.40 electronvolts, and a photon of 1.89 electronvolts.")
def views(see, do, symbols):
    three_views(see, do, symbols, height=9.0)
    see.rounded_rect(1.4, 2.6, 2.6, 8.0, 0.6, color=INK, fill="#F9C9D8", width=0.9)
    see.rounded_rect(1.8, 3.0, 2.2, 7.6, 0.2, color=None, fill="#F472A0")
    for y in (2.1, 8.0):
        see.path([(1.6, y), (2.4, y), (2.4, y + 0.5), (1.6, y + 0.5)], closed=True, color=INK, fill="#9CA3AF", width=0.8)
    see.arrow((3.0, 5.3), (4.4, 5.3), color=LIGHT[3], width=1.6)
    see.path([(4.8, 4.0), (9.6, 4.0), (9.6, 6.6), (4.8, 6.6)], closed=True, color=None, fill="#111111")
    see.segment((8.2, 4.05), (8.2, 6.55), color="#FF3B3B", width=2.2)
    text(see, 7.2, 3.2, "656 nm", INK)
    text(see, 2.0, 1.2, "lamp", INK)
    for at, n, l, form, name in ((2.5, 3, 1, "pz", "3p"), (7.9, 2, 0, "s", "2s")):
        cut(do, (at, 5.3), K, lambda x, z, n=n, l=l, form=form: psi(n, l, form, x, 0 * x, z) ** 2, 23 if l else 15, n=181, steps=(0.01, 0.04, 0.12, 0.3), top=None if l else 0.0022,
            colours=(SQUARE, SQUARE), frame_it=False)
        text(do, at, 1.9, name, INK, size="small")
    do.arrow((4.9, 5.3), (6.1, 5.3), color=INK, width=1.4)
    x0 = 9.7 - 500 / A0 * K
    do.segment((x0, 0.8), (9.7, 0.8), color=INK, width=1.4)
    text(do, x0, 0.8, "500 pm", INK, "left", gap=3)
    for y, words in ((7.0, "$n = 3$"), (3.2, "$n = 2$")):
        symbols.segment((2.6, y), (6.0, y), color=TOTAL, width=1.8)
        text(symbols, 2.4, y, words, INK, "left", gap=0)
    symbols.arrow((4.3, 6.9), (4.3, 3.35), color=KINETIC, width=1.6)
    text(symbols, 6.2, 7.0, "$-1.51$ eV", INK, "right", gap=0)
    text(symbols, 6.2, 3.2, "$-3.40$ eV", INK, "right", gap=0)
    text(symbols, 4.7, 5.55, "photon", KINETIC, "right", gap=0)
    text(symbols, 4.7, 4.65, "1.89 eV", KINETIC, "right", gap=0)
    text(symbols, 5.0, 1.4, r"$E_n = -\dfrac{13.6\ \mathrm{eV}}{n^2}$", INK)
