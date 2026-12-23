"""P4, Chapter 2, fig:fad-dye-that-fades. The crystal violet ion and its colourless carbinol, both from the records."""

from _p4_02 import FULL, HIDDEN, page

from chb.figlib import figure
from chb.figlib import molecules as ml


@figure("p4-02-dye-that-fades", size=(FULL, 2.6), kind="mechanism",
        alt="Left, the violet ion: a carbon atom in the middle with three rings around it, each with a nitrogen atom and two methyl groups; one nitrogen "
            "carries the positive charge. An arrow with hydroxide leads to the right, where the carbon in the middle also carries an OH group and has no "
            "double bond any more.")
def fades(c):
    page(c, FULL, 2.6)
    ion, base = ml.structure("structures/crystal-violet-ion.yaml"), ml.structure("structures/crystal-violet-carbinol.yaml")
    ml.skeletal(c, ion, at=(3.0, 3.4), bond=0.55, highlight=(1,))
    ml.skeletal(c, base, at=(10.4, 3.4), bond=0.55, highlight=(1,))
    c.arrow((6.0, 3.4), (7.4, 3.4), color="ink", width=1.1)
    c.label((6.7, 3.8), "\\mathrm{OH^-}", pos="center")
    c.text((3.0, 0.3), "violet", pos="center", color=HIDDEN)
    c.text((10.4, 0.3), "no colour", pos="center", color="muted")
