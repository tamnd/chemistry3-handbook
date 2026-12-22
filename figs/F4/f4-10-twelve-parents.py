"""F4, Chapter 10, fig:rin-twelve. Twelve rings with names of their own, the group of each in colour."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import MARK, molecule, page, upright

TOLUENE = molecules.structure("structures/toluene.yaml")
XYLENE = molecules.structure("structures/1-4-xylene.yaml")
STYRENE = molecules.structure("structures/styrene.yaml")
CUMENE = molecules.structure("structures/cumene.yaml")
PHENOL = molecules.structure("structures/phenol.yaml")
ANISOLE = molecules.structure("structures/anisole.yaml")
ANILINE = molecules.structure("structures/aniline.yaml")
ACETOPHENONE = molecules.structure("structures/acetophenone.yaml")
BENZALDEHYDE = molecules.structure("structures/benzaldehyde.yaml")
BENZOIC = molecules.structure("structures/benzoic-acid.yaml")
BENZAMIDE = molecules.structure("structures/benzamide.yaml")
BENZONITRILE = molecules.structure("structures/benzonitrile.yaml")
ROWS = (((TOLUENE, "toluene", "methylbenzene"), (XYLENE, "xylene", "dimethylbenzene"), (STYRENE, "styrene", "ethenylbenzene"),
         (CUMENE, "cumene", "(propan-2-yl)benzene")),
        ((PHENOL, "phenol", "benzenol"), (ANISOLE, "anisole", "methoxybenzene"), (ANILINE, "aniline", "benzenamine"),
         (ACETOPHENONE, "acetophenone", "1-phenylethan-1-one")),
        ((BENZALDEHYDE, "benzaldehyde", "benzenecarbaldehyde"), (BENZOIC, "benzoic acid", "benzenecarboxylic acid"),
         (BENZAMIDE, "benzamide", "benzenecarboxamide"), (BENZONITRILE, "benzonitrile", "benzenecarbonitrile")))


@figure("f4-10-twelve-parents", size=(FULL, 3.5), aspect="auto", kind="structure",
        alt="Twelve benzene rings with a group. First row: toluene with CH3, xylene with two CH3, styrene with CH=CH2, cumene with CH(CH3)2. "
            "Second row: phenol with OH, anisole with OCH3, aniline with NH2, acetophenone with COCH3. Third row: benzaldehyde with CHO, "
            "benzoic acid with COOH, benzamide with CONH2, benzonitrile with CN.")
def twelve_parents(c):
    page(c, FULL, 3.5)
    for r, row in enumerate(ROWS):
        for k, (mol, old, new) in enumerate(row):
            x, y = 1.45 + 3.2 * k, 7.55 - 2.92 * r
            ring = [i + 1 for i in mol.rings()[0]]
            on = [i for i in range(1, len(mol.atoms) + 1) if i not in ring]
            at = next(n for n in ring if min(on) - 1 in mol._near(n - 1) or any(m + 1 in on for m in mol._near(n - 1)))
            first = next(m + 1 for m in mol._near(at - 1) if m + 1 in on)
            molecule(c, upright(mol, first, at, 30), (x, y), bond=0.56, around=ring, highlight=on)
            c.text((x + 0.3, y - 0.95), rf"\strut \textbf{{{old}}}", color=MARK)
            c.label((x + 0.3, y - 1.36), rf"\text{{\strut {new}}}", pos="center", color="mutedtext", size="footnotesize")
