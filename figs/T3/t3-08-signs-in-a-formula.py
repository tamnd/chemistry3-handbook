"""T3, Chapter 8, fig:dgr-signs-in-a-formula. Two signs that help and three signs that stop the work, each on one molecule."""

from _t3 import RIGHT, WRONG, page, words
from _t3_08 import mol

from chb.figlib import FULL, figure


@figure("t3-08-signs-in-a-formula", size=(FULL, 3.5), kind="molecule-3d",
        alt="Five small molecules. Methyl benzoate has its ester marked in blue-green, hexanol has its free end and its OH group "
            "marked. Chlorobenzene has its chlorine marked in red, neopentyl glycol its middle carbon, nitrobenzene its nitro "
            "group.")
def views(c):
    page(c, FULL, 3.5)
    words(c, 0.3, 8.4, "here life can begin", pos="right", colour=RIGHT)
    mol(c, 3.0, 6.6, "methyl benzoate", s=0.62, marks={1: RIGHT, 2: RIGHT, 3: RIGHT})
    words(c, 3.0, 5.2, "an ester")
    mol(c, 9.6, 6.6, "hexanol", s=0.75, marks={0: RIGHT, 6: RIGHT})
    words(c, 9.6, 5.2, "a free end, and an OH group")
    c.segment((0.3, 4.75), (13.1, 4.75), color="light", width=0.8)
    words(c, 0.3, 4.3, "here the work stops", pos="right", colour=WRONG)
    mol(c, 2.3, 2.4, "chlorobenzene", s=0.62, marks={0: WRONG})
    words(c, 2.3, 0.9, "a halogen atom")
    mol(c, 6.7, 2.4, "neopentyl glycol", s=0.72, marks={2: WRONG})
    words(c, 6.7, 0.9, ["a carbon atom with", "four carbon neighbours"])
    mol(c, 11.2, 2.4, "nitrobenzene", s=0.62, marks={0: WRONG})
    words(c, 11.2, 0.9, "a nitro group on a ring")
