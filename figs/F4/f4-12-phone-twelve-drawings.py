"""F4, Chapter 12, fig:smi-phone-drawings. The twelve molecules of the game with the telephone."""

from _f4_12 import MARK, molecules, page, skeleton

from chb import molecule as mole
from chb.figlib import FULL, figure

TWELVE = (
    ("OCC", "ethanol", molecules.structure("structures/ethanol.yaml")),
    ("CC(=O)C", "acetone", molecules.structure("structures/acetone.yaml")),
    ("NC(=O)N", "urea", molecules.structure("structures/urea.yaml")),
    ("OC(=O)C", "acetic acid", molecules.structure("structures/acetic-acid.yaml")),
    ("OCC(O)CO", "glycerol", molecules.structure("structures/glycerol.yaml")),
    ("CC(O)C(=O)O", "lactic acid", molecules.structure("structures/lactic-acid.yaml")),
    ("O=CC=Cc1ccccc1", "cinnamaldehyde", molecules.structure("structures/cinnamaldehyde.yaml")),
    ("COc1cc(C=O)ccc1O", "vanillin", molecules.structure("structures/vanillin.yaml")),
    ("CC(=O)Nc1ccc(O)cc1", "paracetamol", molecules.structure("structures/paracetamol.yaml")),
    ("OC(=O)CC(O)(C(=O)O)CC(=O)O", "citric acid", molecules.structure("structures/citric-acid.yaml")),
    ("CC(C)Cc1ccc(cc1)C(C)C(=O)O", "ibuprofen", molecules.structure("structures/ibuprofen.yaml")),
    ("CC1=C(C(C)(C)CCC1)C=CC(C)=CC=CC(C)=CCO", "vitamin A", molecules.structure("structures/retinol.yaml")),
)
ROWS = ((7.55, (3.1, 3.3, 3.3, 3.7), 0.62), (4.5, (3.0, 3.0, 4.2, 3.26), 0.5), (1.5, (2.9, 2.9, 3.2, 4.46), 0.38))


@figure("f4-12-phone-twelve-drawings", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Twelve numbered skeletal formulas with their names: ethanol, acetone, urea, acetic acid, glycerol, lactic acid, cinnamaldehyde, vanillin, paracetamol, citric acid, ibuprofen and vitamin A.")
def twelve(c):
    page(c, FULL, 3.55)
    n = 0
    for y, wide, bond in ROWS:
        x = 0.0
        for w in wide:
            words, name, mol = TWELVE[n]
            assert mole.read(words).formula == mol.formula
            n += 1
            skeleton(c, mol, (x + w / 2, y + 0.25), 0.47 if n == 10 else bond)
            c.text((x + w / 2, y - 1.12), rf"\strut {n} \ {name}", color=MARK, size="small")
            x += w
