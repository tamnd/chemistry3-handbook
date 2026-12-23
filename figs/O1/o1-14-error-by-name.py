"""O1, Chapter 14, fig:map-error-name. Ethoxybenzene and one name for two rows."""

from _o1_14 import WRONG, cross, hook, mol, page, plus, way, words

from chb.figlib import FULL, figure

H = 2.4


@figure("o1-14-error-by-name", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows for the target ethoxybenzene. Above, ethoxide and bromobenzene: nothing happens, and a cross stands at the "
            "end. Below, the ion of phenol and bromoethane: ethoxybenzene forms, and the row has a hook.")
def by_name(c):
    page(c, FULL, H)
    mol(c, "ethoxide", 0.5, 4.6, 0.85)
    plus(c, 3.1, 4.6)
    mol(c, "bromobenzene", 3.6, 4.6, 0.85)
    way(c, 7.0, 4.6, 0.9)
    words(c, 8.4, 4.6, "nothing", WRONG, "right")
    cross(c, 12.9, 4.6)
    mol(c, "phenoxide", 0.5, 1.5, 0.85)
    plus(c, 3.9, 1.5)
    mol(c, "bromoethane", 4.4, 1.5, 0.85)
    way(c, 7.0, 1.5, 0.9)
    mol(c, "ethoxybenzene", 8.4, 1.5, 0.85)
    hook(c, 12.9, 1.5)
