"""Q2, Chapter 1, fig:pln-zero. A ladder of energy from thirteen particles over three atoms to one molecule, with a break."""
from _q2_01 import FILL, FULL, GOOD, HF, INK, KJ, figure, lines, np, page, rows, structure, molecule, tint

ATOMS = rows("Q1", "atoms-hf", "extract", "atoms.csv")


@figure("q2-01-zero-of-the-energy", size=(FULL, 3.5), kind="drawing",
        alt="A vertical scale of energy with a zigzag break and three levels. On top, at zero, one nucleus with charge eight, two protons and ten electrons far apart. "
            "Far below, at minus 75.82 hartree, three single atoms. A little lower, at minus 76.07 hartree, one water molecule. The first step is labelled 199,000 kilojoules per mole, the second 652.")
def zero(c):
    page(c, FULL, 3.5)
    c.path([(1.6, 0.4), (1.6, 4.55), (1.4, 4.75), (1.8, 4.95), (1.6, 5.15), (1.6, 8.5)], color="ink", width=1.0, arrow="->")
    lines(c, 1.75, 8.55, "energy in hartree", pos="right", color="muted")
    top, mid, low = 7.6, 2.55, 1.1
    for y, words in ((top, "0"), (mid, "−75.82"), (low, "−76.07")):
        c.segment((1.45, y), (1.75, y), width=1.0)
        lines(c, 1.35, y, words, pos="left")
        c.segment((1.8, y), (7.9, y), color="light", width=0.9)
    # the particles
    rng = np.random.default_rng(11)
    for i, (x, r, k) in enumerate(((3.0, 0.2, "8+"), (5.0, 0.13, "+"), (7.0, 0.13, "+"))):
        c.circle((x, 7.1 + 0.25 * (i % 2)), r, color=None, fill="#111827", layer=FILL)
        c.text((x + 0.42, 7.1 + 0.25 * (i % 2)), k, color="ink")
    for i in range(10):
        c.circle((2.4 + 0.5 * i, 6.2 + 0.35 * rng.random() + (0.45 if i % 3 == 0 else 0)), 0.055, color=None, fill="#1D4ED8", layer=FILL)
    lines(c, 8.1, 7.45, "3 nuclei and 10 electrons,", "far apart and at rest", pos="right")
    # the atoms
    for x, r, s in ((3.2, 0.42, "O"), (5.0, 0.27, "H"), (6.6, 0.27, "H")):
        c.circle((x, mid + 0.55), r, color=INK, fill=tint(HF, 0.8), width=0.8)
        c.text((x, mid + 0.55), s)
    lines(c, 8.1, mid + 0.55, "3 free atoms", pos="right")
    molecule(c, structure("structures/water.yaml"), scale=0.62, at=(4.75, low + 0.5))
    lines(c, 8.1, low + 0.3, "1 molecule of water", pos="right")
    c.path([(11.9, top), (11.9, mid)], color=HF, width=1.6, arrow="->")
    lines(c, 12.05, 5.2, "199 060", "kJ/mol", pos="right", color=HF)
    c.path([(11.9, mid), (11.9, low)], color=GOOD, width=1.6, arrow="->")
    lines(c, 12.05, 2.05, "652", "kJ/mol", pos="right", color=GOOD)
    assert round(75.8188 * KJ, -1) == 199060 and round((76.0670 - 75.8188) * KJ) == 652
