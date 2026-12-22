"""F4, Chapter 12, fig:smi-both. L- and D-alanine: the view from the methyl group, the usual drawing and the line."""

import numpy as np
from _f4_12 import MARK, line, molecules, page, parity, skeleton, text, write

from chb import molecule as mole
from chb.figlib import FULL, figure
from chb.figlib import elements as el

ALA = molecules.structure("structures/alanine-l.yaml")
WALK = [1, 2, 4, 5, 6, 3]                    # CH3, the centre, C, O, O, N
L = write(ALA, WALK)
assert text(L) == "C[C@@H](C(=O)O)N"
MIRROR = mole.read(ALA.smiles.replace("@", "@@"))
MIRROR.xy = ALA.xy
D = write(MIRROR, WALK)
assert text(D) == "C[C@H](C(=O)O)N"


def turn(mol):
    """+1 when H, C and N go round against the clock for an eye at the methyl group."""
    near, s = mol.atoms[1].stereo
    return s * parity(near, [0, mole.HYDROGEN, 3, 2])


@figure("f4-12-alanine-both", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Two halves, L-alanine and D-alanine. Each has a view from the methyl group: a centre with CH3 on a wedge toward the eye, and H, COOH and NH2 "
            "around it, with the clock for L and against it for D. Beside it stands the usual zigzag drawing, with NH2 on a wedge for L and on a hashed bond "
            "for D. The line for L has two at signs and the line for D has one.")
def alanine_both(c):
    page(c, FULL, 2.35)
    for x, mol, toks, name in ((-0.1, ALA, L, "L-alanine"), (6.85, MIRROR, D, "D-alanine")):
        p, s = np.array([x + 1.9, 3.75]), turn(mol)
        for k, (word, colour) in enumerate((("H", "ink"), (r"\mathrm{COOH}", el.word_colour("O")), (r"\mathrm{NH_2}", el.word_colour("N")))):
            a = np.radians(90 + s * 120 * k)
            u = np.array([np.cos(a), np.sin(a)])
            c.segment(p, p + 0.98 * u, color="ink", width=1.2)
            shift = np.array([0.32 * np.sign(round(u[0], 3)), 0.0])
            c.text(p + 1.24 * u + shift, f"${word}$" if "\\" in word else word, color=colour)
        w = np.array([0.0, -1.0])
        c.polygon([p, p + 0.95 * w + [0.11, 0], p + 0.95 * w - [0.11, 0]], fill="ink", color=None)
        c.text(p + 1.24 * w, r"$\mathrm{CH_3}$")
        skeleton(c, mol, (x + 5.05, 3.75), bond=0.85)
        lit = {i for i, t in enumerate(toks) if t.atom == 2 and t.kind == "atom"}
        line(c, x + 3.3, 1.35, toks, pitch=0.3, size="large", centre=True, lit=lit, plain=True)
        c.text((x + 3.3, 0.5), rf"\strut {name}", color=MARK)
    c.segment((6.66, 0.4), (6.66, 5.5), color="light", width=0.8)
