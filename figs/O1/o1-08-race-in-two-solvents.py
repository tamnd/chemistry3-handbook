"""O1, Chapter 8, fig:sub-race. The order that the chapter foretells for four bromides in two racks. A drawing, not a report."""

import numpy as np
from _o1_08 import CENTRE, IN, page, tint, words

from chb.figlib import FULL, figure, molecules

FOUR = (("1-bromobutane", ("1-bromo-", "butane")), ("1-bromo-2-methylpropane", ("1-bromo-2-", "methylpropane")), ("2-bromobutane", ("2-bromo-", "butane")),
        ("2-bromo-2-methylpropane", ("2-bromo-2-", "methylpropane")))
RACKS = (("iodide in", "propanone", IN, ((3, "first"), (1, "?"), (1, "?"), (0, "clear"))),
         ("silver salt", "in ethanol", CENTRE, ((0, "last"), (0, "last"), (1, "second"), (3, "first"))))


def tube(c, x, y, cloud, colour, rng):
    """A tube of 0.8 by 1.8 with its lowest point at y. cloud is 0, 1 or 3."""
    a = np.linspace(np.pi, 2 * np.pi, 24)
    low = [(x + 0.38 * np.cos(t), y + 0.38 + 0.38 * np.sin(t)) for t in a]
    c.polygon([(x - 0.38, y + 1.25), *low, (x + 0.38, y + 1.25)], fill=tint(colour, 0.9), color=None)
    for px, py in rng.uniform((-0.3, 0.3), (0.3, 1.18), (45 * cloud, 2)):
        c.circle((x + px, y + py), 0.045, fill=tint("ink", 0.45), color=None, n=10)
    if cloud:
        for px in np.linspace(-0.22, 0.22, 4 * cloud):
            c.circle((x + px, y + 0.17 + 0.5 * px * px), 0.045, fill=tint("ink", 0.45), color=None, n=10)
    c.path([(x - 0.46, y + 1.8), (x - 0.38, y + 1.7), *low, (x + 0.38, y + 1.7), (x + 0.46, y + 1.8)], color="ink", width=1.0)


@figure("o1-08-race-in-two-solvents", size=(FULL, 3.2), kind="drawing",
        alt="Four bromides in a row, 1-bromobutane, 1-bromo-2-methylpropane, 2-bromobutane and 2-bromo-2-methylpropane, and below each of them two tubes. In the rack with iodide in propanone "
            "the first tube is cloudy and marked first, the two in the middle are a little cloudy with a question mark, and the last one is clear. In the rack with the silver salt in ethanol the "
            "last tube is cloudy and marked first, the third is marked second, and the other two are clear and marked last.")
def race(c):
    page(c, FULL, 3.2)
    rng = np.random.default_rng(1)
    xs = [3.35 + 2.85 * k for k in range(4)]
    for x, (name, text) in zip(xs, FOUR, strict=True):
        mol = molecules.structure(f"structures/{name}.yaml")
        xy = np.array(mol.xy)
        middle = (xy.min(axis=0) + xy.max(axis=0)) / 2
        molecules.skeletal(c, mol, at=np.array([x, 7.2]) + 0.55 * (xy[0] - middle), bond=0.55)
        words(c, x, 6.25, text[0], size="scriptsize")
        words(c, x, 5.92, text[1], size="scriptsize")
    for y, (one, two, colour, tubes) in zip((3.35, 0.45), RACKS, strict=True):
        c.rounded_rect(2.0, y - 0.2, 13.2, y + 2.15, 0.12, fill=tint(colour, 0.95), color=tint(colour, 0.4), width=0.8)
        words(c, 0.15, y + 1.15, one, colour, "right")
        words(c, 0.15, y + 0.7, two, colour, "right")
        for x, (cloud, text) in zip(xs, tubes, strict=True):
            tube(c, x - 0.35, y, cloud, colour, rng)
            words(c, x + 0.25, y + 0.9, text, "ink", "right")
