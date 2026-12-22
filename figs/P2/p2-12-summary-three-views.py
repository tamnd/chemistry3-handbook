"""P2, Chapter 12, fig:cor-summary-three-views. The chapter in two rows: down by itself, and up with a push."""

import math
import random

from _p2_12 import ELECTRON, IRON, WATER, crumbs, drop, electron, plate
from _p2_12_push import source, tank

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

STRIP = "#8E949B"                                                              # the metal in the lower row
UP, LOW = 3.3, -0.45                                                           # the floor of the two rows


def strip(c, x0, y0, x1, y1, colour):
    """A piece of metal in the close view."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.7, fill=tint(colour, 0.6), layer=BACK)


def molecule(c, x, y, angles):
    """An oxygen atom with a hydrogen atom at each angle."""
    for a in angles:
        el.atom(c, (x + 0.3 * math.cos(math.radians(a)), y + 0.3 * math.sin(math.radians(a))), "H", r=0.16, show="none")
    el.atom(c, (x, y), "O", r=0.25)


@figure("p2-12-summary-three-views", size=(FULL, 3.25), kind="three-views",
        alt="Six pictures in two rows. Upper row, down by itself: a drop on iron with rust in it; an iron atom goes into the "
            "water as an ion and its two electrons go through the metal to an oxygen molecule; the halves of iron and "
            "oxygen, with a negative Gibbs energy. Lower row, up with a push: two strips of metal in water, joined to "
            "a source, with twice as many bubbles on one as on the other; two water molecules take two electrons at the "
            "metal, one hydrogen molecule leaves and two hydroxide ions stay; the splitting of water, the least voltage "
            "and the law of Faraday.")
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
    # with a push: water that is split
    tank(c, 0.2, LOW, 3.1, 1.55, lip=0.3)
    for x, m, seed in ((0.85, 22, 4), (2.65, 11, 9)):                          # two bubbles of hydrogen for one of oxygen
        plate(c, x - 0.1, LOW + 0.3, x + 0.1, LOW + 1.95, STRIP, width=0.6)
        ph.wire(c, [(x, LOW + 1.95), (x, LOW + 2.3), (1.75 + math.copysign(0.3, x - 1.75), LOW + 2.3)])
        rnd = random.Random(seed)
        for _ in range(m):
            side = rnd.choice((-1, 1))
            c.circle((x + side * rnd.uniform(0.17, 0.38), LOW + rnd.uniform(0.35, 1.45)), 0.045, n=10, width=0.5)
    source(c, 1.75, LOW + 2.3, 0.3)
    c.path([(x0, LOW + 1.05), (x0 + 4.6, LOW + 1.05), (x0 + 4.6, LOW + 2.65), (x0, LOW + 2.65)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    strip(c, x0, LOW + 0.1, x0 + 4.6, LOW + 1.05, STRIP)
    for y in (1.5, 2.2):                                                       # two water molecules come
        molecule(c, x0 + 0.55, LOW + y, (30, 150))
        c.arrow((x0 + 1.0, LOW + y - 0.05), (x0 + 1.6, LOW + 1.62 + 0.15 * (y - 1.5)), color="muted", dash="dashed")
    c.arrow((x0 + 0.3, LOW + 0.55), (x0 + 1.55, LOW + 0.55), color=ELECTRON, width=1.0)
    for d in (1.8, 2.15):                                                      # and two electrons
        electron(c, (x0 + d, LOW + 0.55), 0.15)
    c.arrow((x0 + 1.98, LOW + 0.77), (x0 + 1.98, LOW + 1.18), color=ELECTRON, width=0.8)
    for d in (-0.14, 0.14):                                                    # one hydrogen molecule leaves
        el.atom(c, (x0 + 2.35 + d, LOW + 2.2), "H", r=0.19, show="none")
    c.arrow((x0 + 2.1, LOW + 1.5), (x0 + 2.3, LOW + 1.9), color="muted", dash="dashed")
    for y in (1.5, 2.2):                                                       # two hydroxide ions stay
        molecule(c, x0 + 3.45, LOW + y, (30,))
        c.text((x0 + 4.02, LOW + y + 0.27), "\u2212", gap=0)
    # the symbols
    X = 9.75
    for y, words in ((UP + 2.2, "\\mathrm{Fe \\to Fe^{2+} + 2\\,e^-}"),
                     (UP + 1.5, "\\mathrm{O_2 + 2\\,H_2O + 4\\,e^- \\to 4\\,OH^-}"),
                     (UP + 0.7, "\\Delta G < 0"),
                     (LOW + 2.3, "\\mathrm{2\\,H_2O \\to 2\\,H_2 + O_2}"),
                     (LOW + 1.5, "\\Delta G > 0,\\quad V \\ge \\frac{\\Delta G}{zF}"),
                     (LOW + 0.55, "m = \\frac{M\\,I\\,t}{z\\,F}")):
        c.label((X, y), words, pos="right", gap=0)
