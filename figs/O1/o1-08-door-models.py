"""O1, Chapter 8, fig:sub-doors. Five bromides from behind, each atom as large as the room that it takes, the still picture of
interactive/door-models. The radii are the van der Waals radii of _o1_charge.py: H 1.10, C 1.70 and Br 1.85 angstroms."""

from _o1_08 import DOORS, crowd, door, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
# The helper can read any file of mechanisms/. With one of them named here, the record of this picture depends on that file only, and
# a new mechanism of another chapter does not make it old.
MECHANISM = "hydroxide-and-bromomethane"
VIEWS = [door(n) for n in DOORS]
SHARE = [round(100 * v[-1]) for v in VIEWS]
assert SHARE[0] > 1.5 * SHARE[1] and SHARE[4] < SHARE[1] / 1.5, SHARE
SAY = ("bromomethane", "bromoethane", "1-bromopropane", "1-bromo-2-\nmethylpropane", "1-bromo-2,2-\ndimethylpropane")


@figure("o1-08-door-models", size=(FULL, 1.8), kind="molecule-3d",
        alt="Five molecules in a row, seen from the side away from bromine, as balls that touch. In the first one a large part of the green carbon atom is free. "
            "In the next three a chain stands beside it. In the last one a methyl group stands in front of it, and only a thin part is seen.")
def door_models(c):
    page(c, FULL, 1.8)
    for x, (record, _, places, first, _, _, _), say, s in zip((1.2, 3.75, 6.5, 9.3, 12.05), VIEWS, SAY, SHARE, strict=True):
        crowd(c, record, (x, 2.55), 0.385, 0, 0, green=(first,), xyz=places)
        for k, line in enumerate(say.split("\n")):
            words(c, x, 1.15 - 0.42 * k, line)
