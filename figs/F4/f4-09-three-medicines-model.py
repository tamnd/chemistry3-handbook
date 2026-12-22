"""F4, Chapter 9, fig:grp-three-medicines. Aspirin, paracetamol and ibuprofen as models. The moving figure is
interactive/three-medicines."""

from _f4_groups import page
from _f4_tags import STRUT

from chb.figlib import FULL, figure, models, molecules

ROW = ((2.0, molecules.structure("structures/aspirin.yaml"), 0, -20, "aspirin"),
       (6.3, molecules.structure("structures/paracetamol.yaml"), 15, 5, "paracetamol"),
       (11.0, molecules.structure("structures/ibuprofen.yaml"), 30, 50, "ibuprofen"))


@figure("f4-09-three-medicines-model", size=(FULL, 2.0), aspect="auto", kind="molecule-3d",
        alt="Three models of balls and sticks beside each other: aspirin, paracetamol and ibuprofen. Each has a flat ring of "
            "six carbons. Red balls are oxygen, the blue ball in paracetamol is nitrogen, and small white balls are hydrogen.")
def three_medicines_model(c):
    page(c, FULL, 2.0)
    for x, mol, turn, tilt, name in ROW:
        models.molecule(c, mol, turn=turn, tilt=tilt, scale=0.38, at=(x, 3.45))
        c.text((x, 1.0), STRUT + name)
