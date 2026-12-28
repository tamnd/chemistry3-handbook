"""Q2, Chapter 9, fig:spr-kinds. Carbon in five places and its number in MMFF94."""

from _q2_09 import FIELD, FULL, field, molecule, page, record, words

from chb.figlib import figure


@figure("q2-09-kinds-of-one-atom", size=(FULL, 2.3), kind="molecule-3d",
        alt="Five small models with a number under each: methane, kind 1; ethene, kind 2; formaldehyde, kind 3; ethyne, kind 4; benzene, kind 37. The carbon "
            "atoms are dark, hydrogen is white and oxygen is red.")
def fig(c):
    page(c, FULL, 2.3)
    known = {(r["molecule"], r["kind"]) for r in field("kinds") if r["element"] == "C"}
    for i, (name, kind, turn, tilt, scale, at) in enumerate((("methane", 1, 20, 12, 0.85, 1.35), ("ethene", 2, 14, 20, 0.62, 3.9), ("formaldehyde", 3, 12, 14, 0.72, 6.45),
                                                             ("ethyne", 4, 10, 8, 0.6, 9.0), ("benzene", 37, 8, 24, 0.46, 11.9))):
        assert (name, str(kind)) in known
        molecule(c, record(name), (at, 3.75), scale=scale, turn=turn, tilt=tilt)
        words(c, at, 1.6, name)
        words(c, at, 0.95, f"kind {kind}", color=FIELD)
