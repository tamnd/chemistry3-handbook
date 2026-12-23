"""S14, Chapter 5, fig:une-clouds-of-hcl-and-nacl. The computed electron clouds of two molecules, with lines of equal density."""

from _s14_05 import page, words
from _s14_04 import cloud
from chb.figlib import FULL, figure

PM = 0.0105                                        # centimetres for 1 pm


@figure("s14-05-clouds-of-hcl-and-nacl", size=(FULL, 2.2), kind="orbital",
        alt="Two clouds drawn with lines of equal density. Left, HCl: one round cloud about chlorine with a small bulge at hydrogen. Right, NaCl: a small "
            "round part about sodium and a large round part about chlorine, with a thin waist between them.")
def two(c):
    page(c, FULL, 2.2)
    for x, name, path, d, plus in ((3.0, "HCl", "data/P1/bond-clouds/extract/hcl-cloud.csv", 127.4552, "H"),
                                   (9.6, "NaCl", "data/P1/bond-clouds/extract/nacl-cloud.csv", 236.0795, "Na")):
        cloud(c, path, (-d / 2, d / 2), (x, 3.2), PM, box=(345, 230))
        c.label((x - PM * d / 2, 0.75), rf"\mathrm{{{plus}}}", pos="center")
        c.label((x + PM * d / 2, 0.75), r"\mathrm{Cl}", pos="center")
        words(c, (x + PM * d / 2 + 1.75 + (0.35 if name == "NaCl" else 0), 5.1), name)
