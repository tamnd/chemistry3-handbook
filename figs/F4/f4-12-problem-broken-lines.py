"""F4, Chapter 12, fig:smi-problem-broken. Five molecules, and under each a line with one mistake."""

from _f4_12 import MARK, MINUS, code, molecules, page, skeleton, tint

from chb.figlib import FULL, figure

# (a), (b) and (c) cannot be read; (d) and (e) are lines of other molecules
FIVE = (("a", "toluene", "Cc1ccccc", molecules.structure("structures/toluene.yaml")), ("b", "ethyl acetate", "CCOC=(O)C", molecules.structure("structures/ethyl-acetate.yaml")),
        ("c", "naphthalene", "c1ccc2ccccc2c2", molecules.structure("structures/naphthalene.yaml")), ("d", "glycerol", "OCCOCO", molecules.structure("structures/glycerol.yaml")),
        ("e", "L-alanine", "C[C@H](C(=O)O)N", molecules.structure("structures/alanine-l.yaml")))
PLACES = ((0.1, 3.85), (4.55, 3.85), (9.0, 3.85), (2.3, 0.35), (6.8, 0.35))


@figure("f4-12-problem-broken-lines", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Five cards. Each has a name, a skeletal formula and a wrong line. (a) toluene, C c1 c c c c c. (b) ethyl acetate, C C O C = (O) C. (c) naphthalene, c1 c c c2 c c c c c2 c2. "
            "(d) glycerol, O C C O C O. (e) L-alanine, C [C@H] (C (=O) O) N.")
def broken(c):
    page(c, FULL, 2.85)
    for (key, name, words, mol), (x, y) in zip(FIVE, PLACES, strict=True):
        c.rounded_rect(x, y, x + 4.3, y + 3.2, 0.1, fill="white", color="muted", width=0.9)
        c.label((x + 0.15, y + 2.85), rf"\strut ({key})", pos="right", math=False, gap=0, color=MARK)
        c.label((x + 0.8, y + 2.85), rf"\strut {name}", pos="right", math=False, gap=0)
        skeleton(c, mol, (x + 2.15, y + 1.65), 0.55)
        c.rounded_rect(x + 0.1, y + 0.1, x + 4.2, y + 0.65, 0.06, fill=tint(MINUS, 0.9), color=None)
        code(c, x + 0.2, y + 0.38, words, size="normalsize")
