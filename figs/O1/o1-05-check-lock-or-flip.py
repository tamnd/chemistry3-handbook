"""O1, Chapter 5, fig:trn-check-lock. Three frames. Which of them can flip?"""

from _o1_05r import page, words

from chb.figlib import FULL, figure, molecules

H = 1.5


@figure("o1-05-check-lock-or-flip", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three skeletal drawings: A a ring of six carbon atoms with a tert-butyl group, B trans-decalin with its two hydrogen atoms on opposite sides, "
            "and C cis-decalin with both on one side.")
def lock_or_flip(c):
    page(c, FULL, H)
    names = ("tert-butylcyclohexane", "decalin-trans", "decalin-cis")
    records = (molecules.structure("structures/tert-butylcyclohexane.yaml"), molecules.structure("structures/decalin-trans.yaml"),
               molecules.structure("structures/decalin-cis.yaml"))
    for k, mol in enumerate(records):
        assert mol.record["id"] == names[k]
        x = 2.2 + 4.5 * k
        molecules.skeletal(c, mol, at=(x, 2.3))
        words(c, x, 0.4, rf"\textbf{{{'ABC'[k]}}}")
