"""E1, Chapter 2, fig:hai-heads. Lauryl sulfate, laureth sulfate and a betaine: one kind of tail and three heads."""

from _e1 import MINUS, PLAIN, page
from _e1_02 import FILL, STRUT, tint

from chb.figlib import FULL, figure
from chb.figlib import molecules as mo

MOLS = (("structures/dodecyl-sulfate.yaml", "Sodium Lauryl Sulfate", "a minus, close to the tail", MINUS), ("structures/dodecyl-diethylene-glycol-sulfate.yaml", "Sodium Laureth Sulfate", "a minus, farther away", MINUS),
        ("structures/lauramidopropyl-betaine.yaml", "Cocamidopropyl Betaine", "a plus and a minus", PLAIN))


@figure("e1-02-mild-and-strong-heads", size=(FULL, 3.0), kind="structure",
        alt="Three formulas with the same zigzag tail of 12 carbon atoms. The first ends in a sulfate with a minus. The second has two links with oxygen between "
            "the tail and the sulfate. The third has a nitrogen with a plus and at its end a group with a minus.")
def heads(c):
    page(c, FULL, 3.0)
    for k, (path, name, words, colour) in enumerate(MOLS):
        mol = mo.structure(path)
        y = 6.05 - 2.55 * k
        at = [(float(a), float(b)) for a, b in mo.skeletal(c, mol, at=(0.4, y), bond=0.5).at]
        chains = [p for p, a in zip(at, mol.atoms, strict=True) if a.symbol != "C"]
        x0, x1 = min(p[0] for p in chains) - 0.4, max(p[0] for p in at) + 0.45
        y0, y1 = min(p[1] for p in at if p[0] > x0) - 0.4, max(p[1] for p in at if p[0] > x0) + 0.4
        c.rounded_rect(x0, y0, x1, y1, 0.2, color=None, fill=tint(colour, 0.85), layer=FILL)
        up = 1.27 + 0.18 * (k == 2)
        c.text((0.3, y + up), STRUT + name, pos="right", gap=0, color=colour)
        c.text((4.6, y + up), STRUT + words, pos="right", gap=0, color="mutedtext")
