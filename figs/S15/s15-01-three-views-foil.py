"""S15, Chapter 1, fig:gra-three-views-foil. Kitchen foil: what you see, what the particles are, what the symbols say."""

from _s15 import MARK

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"
FOIL = "#8A9099"
edge = (26.98 * 1.66054e-24 / 2.70) ** (1 / 3)       # cm, the cube of one atom
assert round(edge * 1e8, 2) == 2.55 and 60_000 <= 1.6e-3 / edge < 65_000


@figure("s15-01-three-views-foil", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Kitchen foil in three views. What you see: a roll with a sheet of foil and the words 16 micrometres thick. What the particles are: a few layers of equal atoms above, a gap with dots, and a few layers below; "
            "an arrow over the whole height says about 60,000 layers. What the symbols say: Al(s), and d = m / (rho A).")
def foil(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    see.path([(2.0, 5.6), (7.4, 5.6), (8.8, 2.2), (0.9, 2.2)], closed=True, width=0.9, fill=tint(FOIL, 0.72))
    for a, b in (((3.0, 4.9), (2.6, 3.0)), ((4.9, 5.2), (5.6, 3.6)), ((6.5, 4.3), (7.2, 2.7))):
        see.path([a, b], color="white", width=1.6)
    see.rounded_rect(1.7, 5.2, 7.7, 6.7, 0.6, width=1.0, fill=tint(FOIL, 0.5))
    see.circle((7.6, 5.95), 0.62, width=0.8, fill="#C9A36B")
    see.circle((7.6, 5.95), 0.3, width=0.6, fill="white")
    see.text((5.0, 8.0), "kitchen foil")
    see.label((5.0, 1.1), r"\text{16 }\mu\text{m thick}", pos="center", color=MARK)
    r = 0.42
    for block in (2.6, 6.55):
        for i in range(8):
            for j in range(3):
                ch.molecule(do, (2.9 + 2 * r * i, block + 2 * r * j), "Al", r, 0.0, "none")
    for x in (3.7, 5.8, 7.9):
        for k in range(3):
            do.circle((x, 5.05 + 0.4 * k), 0.07, fill=MARK, color=None)
    do.arrow((1.6, 5.4), (1.6, 8.65), color=MARK, width=0.9)
    do.arrow((1.6, 5.4), (1.6, 2.2), color=MARK, width=0.9)
    do.text((5.0, 1.1), "about 60,000 layers", color=MARK)
    symbols.label((5.0, 7.5), r"\mathrm{Al(s)}", pos="center")
    symbols.label((5.0, 4.6), r"d = \frac{m}{\rho \, A}", pos="center")
    symbols.text((5.0, 1.1), "thickness from a mass", color=MARK, size="footnotesize")
