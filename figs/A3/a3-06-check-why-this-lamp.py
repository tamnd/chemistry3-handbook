"""A3, Chapter 6, fig:flm-check-lamp. A flame with copper and zinc in it, and three lamps to choose from."""

from _a3 import ANALYTE, DISTURB, dot, page, tint
from _a3_06 import GLOW, STEEL, atom, burner, flame, words
from _a3_numbers import PLASMA

from chb.figlib import WIDE, figure

H = 2.6
LAMPS = (("lamp with a cup of copper", ANALYTE, f"a line at {PLASMA['Cu'][0]:.1f} nm"), ("lamp with a cup of zinc", DISTURB, f"a line at {PLASMA['Zn'][0]:.1f} nm"), ("white lamp", GLOW, "light of all colours"))


@figure("a3-06-check-why-this-lamp", size=(WIDE, H), kind="drawing",
        alt="A flame with four atoms of copper and four atoms of zinc. Beside it three lamps: one with a cup of copper that gives a line at 324.8 nanometres, one with a cup of zinc that gives a line at 213.9 nanometres, and a white lamp.")
def lamps(c):
    page(c, WIDE, H)
    burner(c, 2.0, 1.6, 0.5, 0.6)
    flame(c, 2.0, 1.6, 2.4, 4.6, core=False)
    for x, y in ((1.75, 2.6), (2.35, 3.3), (1.7, 4.0), (2.15, 4.9)):
        atom(c, x, y, 0.13)
    for x, y in ((2.35, 2.5), (1.65, 3.3), (2.3, 4.1), (1.85, 4.6)):
        dot(c, x, y, "disturbance", 0.12)
    for k, (name, ink, light) in enumerate(LAMPS):
        y = 5.2 - 1.75 * k
        c.rounded_rect(4.3, y - 0.45, 6.0, y + 0.45, 0.2, fill=tint(ink, 0.88), color=STEEL, width=1.1)
        if k < 2:
            c.path([(4.8, y + 0.25), (5.3, y + 0.25), (5.3, y + 0.14), (4.92, y + 0.14), (4.92, y - 0.14), (5.3, y - 0.14), (5.3, y - 0.25), (4.8, y - 0.25)], closed=True, fill=ink, color=ink, width=0.5)
        else:
            c.path([(4.75 + 0.05 * j, y + 0.16 * (-1) ** j) for j in range(11)], color=ink, width=1.2)
        words(c, 6.3, y + 0.21, name, light, pos="right")
    atom(c, 0.35, 0.45, 0.12)
    words(c, 0.6, 0.45, "copper", pos="right")
    dot(c, 2.35, 0.45, "disturbance", 0.12)
    words(c, 2.6, 0.45, "zinc", pos="right")
