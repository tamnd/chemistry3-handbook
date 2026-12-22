"""P2, Chapter 12, fig:cor-summary-three-views. The chapter in two rows: down by itself, and up with a push."""

from _p2_12 import ELECTRON, IRON, WATER, crumbs, drop, electron, plate
from _p2_12_push import SILVER, source, tank

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

UP, LOW = 3.3, -0.45                                                           # the floor of the two rows


def strip(c, x0, y0, x1, y1, colour):
    """A piece of metal in the close view."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.7, fill=tint(colour, 0.6), layer=BACK)


@figure("p2-12-summary-three-views", size=(FULL, 3.25), kind="three-views",
        alt="Six pictures in two rows. Upper row, down by itself: a drop on iron with rust in it; an iron atom goes into the "
            "water as an ion and its two electrons go through the metal to an oxygen molecule; the halves of iron and "
            "oxygen, with a negative Gibbs energy. Lower row, up with a push: a spoon and a sheet of silver joined to a "
            "source; a silver ion takes an electron at the metal and becomes an atom; the half of silver, the least "
            "voltage and the law of Faraday.")
def summary(c):
    for x, words in ((1.75, "what you see"), (6.6, "what the particles do"), (11.9, "what the symbols say")):
        c.text((x, 6.35), words)
    c.text((0, UP + 2.45), "down, by itself", pos="right", gap=0, color="muted")
    c.text((0, LOW + 3.22), "up, with a push", pos="right", gap=0, color="muted")
    c.segment((0, 3.1), (14.1, 3.1), color="muted", width=0.5)
    # by itself: the drop on iron
    plate(c, 0, UP + 0.3, 3.5, UP + 0.95, IRON, 0.5, width=0.7)
    drop(c, 1.75, UP + 0.95, 0.38)
    for s in (-1, 1):
        crumbs(c, 1.75 + 0.85 * s - 0.3, 1.75 + 0.85 * s + 0.3, UP + 0.95, 0.22, n=30, seed=5 + s, size=(0.03, 0.06))
    x0 = 4.3
    c.path([(x0, UP + 1.0), (x0 + 4.6, UP + 1.0), (x0 + 4.6, UP + 2.6), (x0, UP + 2.6)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    strip(c, x0, UP + 0.1, x0 + 4.6, UP + 1.0, IRON)
    for d in (0.5, 1.2):
        el.atom(c, (x0 + d, UP + 0.55), "Fe", r=0.32)
    el.atom(c, (x0 + 1.55, UP + 1.95), "Fe", r=0.38, charge=2)
    c.arrow((x0 + 1.25, UP + 0.95), (x0 + 1.45, UP + 1.5), color="muted", dash="dashed")
    c.arrow((x0 + 1.75, UP + 0.4), (x0 + 3.75, UP + 0.4), color=ELECTRON, width=1.0)
    for d in (2.3, 3.0):
        electron(c, (x0 + d, UP + 0.68), 0.15)
    for d in (-0.21, 0.21):
        el.atom(c, (x0 + 3.85 + d, UP + 1.75), "O", r=0.24)
    c.arrow((x0 + 3.85, UP + 0.98), (x0 + 3.85, UP + 1.45), color="muted", dash="dashed")
    # with a push: the spoon
    tank(c, 0.2, LOW, 3.1, 1.55, lip=0.3)
    plate(c, 0.6, LOW + 0.25, 0.85, LOW + 1.95, SILVER, width=0.6)
    ph.ellipse(c, (2.75, LOW + 0.65), 0.24, 0.36, width=1.8, color=SILVER, fill=tint("#8A7A52", 0.35))
    c.path([(2.7, LOW + 1.0), (2.8, LOW + 1.0), (2.82, LOW + 1.95), (2.68, LOW + 1.95)], closed=True, width=0.5,
           fill=tint("#8A7A52", 0.35))
    ph.wire(c, [(0.72, LOW + 1.95), (0.72, LOW + 2.3), (1.45, LOW + 2.3)])
    ph.wire(c, [(2.75, LOW + 1.95), (2.75, LOW + 2.3), (2.05, LOW + 2.3)])
    source(c, 1.75, LOW + 2.3, 0.3, flip=True)
    c.path([(x0, LOW + 1.05), (x0 + 4.6, LOW + 1.05), (x0 + 4.6, LOW + 2.65), (x0, LOW + 2.65)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    strip(c, x0, LOW + 0.1, x0 + 4.6, LOW + 1.05, SILVER)
    el.atom(c, (x0 + 1.0, LOW + 2.05), "Ag", r=0.36, charge=1)
    c.arrow((x0 + 1.4, LOW + 1.85), (x0 + 2.05, LOW + 1.6), color="muted", dash="dashed")
    electron(c, (x0 + 2.45, LOW + 0.55), 0.15)
    c.arrow((x0 + 0.9, LOW + 0.55), (x0 + 2.2, LOW + 0.55), color=ELECTRON, width=1.0)
    c.arrow((x0 + 2.45, LOW + 0.75), (x0 + 2.45, LOW + 1.05), color=ELECTRON, width=0.8)
    for d in (2.45, 3.2, 3.95):
        el.atom(c, (x0 + d, LOW + 1.42), "Ag", r=0.36)
    # the symbols
    X = 9.75
    for y, words in ((UP + 2.2, "\\mathrm{Fe \\to Fe^{2+} + 2\\,e^-}"),
                     (UP + 1.5, "\\mathrm{O_2 + 2\\,H_2O + 4\\,e^- \\to 4\\,OH^-}"),
                     (UP + 0.7, "\\Delta G < 0"),
                     (LOW + 2.3, "\\mathrm{Ag^+ + e^- \\to Ag}"),
                     (LOW + 1.5, "V \\ge \\frac{\\Delta G}{zF}"),
                     (LOW + 0.55, "m = \\frac{M\\,I\\,t}{z\\,F}")):
        c.label((X, y), words, pos="right", gap=0)
