"""F4, Chapter 12, fig:smi-problem-drawings. Six scents as skeletal formulas."""

from _f4_12 import MARK, molecules, page, skeleton

from chb.figlib import FULL, figure

SIX = (molecules.structure("structures/ethyl-acetate.yaml"), molecules.structure("structures/benzaldehyde.yaml"), molecules.structure("structures/thymol.yaml"),
       molecules.structure("structures/eugenol.yaml"), molecules.structure("structures/geraniol.yaml"), molecules.structure("structures/eucalyptol.yaml"))
PLACES = ((1.9, 4.55), (5.4, 4.55), (9.9, 4.55), (2.4, 1.5), (7.0, 1.5), (11.5, 1.5))


@figure("f4-12-problem-six-drawings", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Six skeletal formulas from (a) to (f): an ester with four carbons, a benzene ring with an aldehyde group, a benzene ring with OH, a methyl group and a branched group of three carbons, "
            "a benzene ring with OH, OCH3 and a chain with a double bond at its end, an open chain with two double bonds, two methyl branches and OH at its end, and a ring with an oxygen bridge.")
def six(c):
    page(c, FULL, 2.55)
    for key, mol, (x, y) in zip("abcdef", SIX, PLACES, strict=True):
        got = skeleton(c, mol, (x, y), 0.6)
        c.text((got.box[0] - 0.4, y + 1.0), rf"\strut ({key})", color=MARK)
