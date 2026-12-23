"""O1, Chapter 6, fig:mir-check-hand. Eight skeletons without wedges for the check question."""

from _o1_06 import mid, page, words

from chb.figlib import FULL, figure, molecules

EIGHT = ("structures/butan-2-ol.yaml", "structures/3-methylpentane.yaml", "structures/3-methylhexane.yaml", "structures/cyclohexanol.yaml",
         "structures/2-methylbutan-1-ol.yaml", "structures/4-chloro-2-methylphenol.yaml", "structures/malic-acid.yaml",
         "structures/2-methylbut-2-ene.yaml")


@figure("o1-06-check-hand-or-not", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Eight skeletons with the letters A to H: A butan-2-ol, B 3-methylpentane, C 3-methylhexane, D cyclohexanol, E 2-methylbutan-1-ol, "
            "F 4-chloro-2-methylphenol, G malic acid and H 2-methylbut-2-ene.")
def eight(c):
    page(c, FULL, 2.2)
    for k, path in enumerate(EIGHT):
        x, y = 1.75 + 3.33 * (k % 4), 4.45 - 2.75 * (k // 4)
        mol = molecules.structure(path)
        assert not any(a.stereo for a in mol.atoms)
        mid(c, mol, x, y, 0.62)
        words(c, x - 1.45, y + 0.85, r"\textbf{" + "ABCDEFGH"[k] + "}")
    c.fixed = 0
