"""E2, Chapter 11: the molecules. The three that stay, the handles, the names of the PFAS, the coat of fluorine, and two sets for problems."""

from _e2_11 import (
    FINE,
    FULL,
    INK,
    STUFF,
    bulk,
    card,
    figure,
    formula,
    models,
    molecules,
    np,
    page,
    words,
)

COLOURS = "real"
YEARS = (837 / 365.25, 6087 / 365.25)     # DDT in the soils of the temperate zone, data/E2/ddt-numbers


@figure("e2-11-look-here-first", size=(FULL, 3.6), kind="molecule-3d",
        alt="Three ball and stick models under each other, each with its name and a time. DDT, two rings and a group with three chlorine atoms, half gone after 2.3 to 17 years in soil. PCB-153, two rings with six chlorine atoms, half gone after about 14 years in the body. PFOS, a straight chain with fluorine all around it, half gone after 3.4 years in the body.")
def look(c):
    page(c, FULL, 3.6)
    c.fixed = 1.0
    assert [f"{v:.2g}" for v in YEARS] == ["2.3", "17"]
    for y, name, said, half, where, turn, tilt, scale in (
            (7.55, "ddt", "DDT", "2.3 to 17 years", "in a soil", 10, 12, 0.5),
            (4.55, "pcb-153", "PCB-153", "about 14 years", "in the body", 20, 25, 0.5),
            (1.85, "pfos", "PFOS", "3.4 years", "in the body", 12, 14, 0.46)):
        models.molecule(c, molecules.structure(f"structures/{name}.yaml"), turn=turn, tilt=tilt, scale=scale, at=(4.2, y))
        words(c, 9.0, y + 0.5, rf"\textbf{{{said}}}", pos="right")
        words(c, 9.0, y, "half is left after", pos="right", size=FINE)
        words(c, 9.0, y - 0.48, f"{half}, {where}", STUFF, pos="right")


@figure("e2-11-weak-place", size=(FULL, 3.0), kind="structure",
        alt="Four skeletal formulas. A, ethyl ethanoate: the bond between the carbon with the double bonded oxygen and the other oxygen is marked. B, a sugar of two rings: the oxygen bridge between the rings is marked. C, an amide: the bond between the carbon with oxygen and the nitrogen is marked. D, PFOS: a chain of eight carbon atoms with two or three fluorine atoms on each, and no mark.")
def weak(c):
    page(c, FULL, 3.0)
    formula(c, "ethyl-acetate", 1.7, 5.9, 0.7, highlight=(3, 4, 6))
    formula(c, "beta-maltose", 6.9, 5.6, 0.62, highlight=(5, 6, 7))
    formula(c, "n-methylethanamide", 11.7, 5.9, 0.7, highlight=(2, 3, 5))
    formula(c, "pfos", 6.73, 1.75, 0.72)
    for x, y, a, b in ((0.3, 7.25, "A", "an ester"), (4.4, 7.25, "B", "a sugar of two rings"), (10.3, 7.25, "C", "an amide"), (0.3, 2.9, "D", "PFOS")):
        words(c, x, y, rf"\textbf{{{a}}} {b}", pos="right")
    words(c, 11.2, 2.9, "no handle in the chain", STUFF, pos="center", size=FINE)


@figure("e2-11-check-last", size=(FULL, 1.8), kind="structure",
        alt="Three skeletal formulas. A: two carbon atoms, an oxygen atom, a carbon atom with a double bonded oxygen and a last carbon atom. B: a ring of six carbon atoms with one more carbon atom on it. C: a ring of six carbon atoms with a chlorine atom on each corner.")
def last(c):
    page(c, FULL, 1.8)
    for x, name, said in ((2.2, "ethyl-acetate", "A"), (6.7, "toluene", "B"), (11.1, "hexachlorobenzene", "C")):
        formula(c, name, x, 2.65, 0.68)
        words(c, x, 0.4, rf"\textbf{{{said}}}")


@figure("e2-11-pfas-names", size=(FULL, 2.8), kind="structure",
        alt="Three names in three cards each, with the formula beside them. PFOS: PF, perfluoro. O, octane, eight carbon atoms. S, sulfonic acid. PFHxS: PF, Hx for hexane, six carbon atoms, S. PFOA: PF, O, eight carbon atoms, A for a carboxylic acid.")
def names(c):
    page(c, FULL, 2.8)
    for y, name, mid, count, end, group in ((5.9, "pfos", "O", "8 carbon", "S", "sulfonic acid"), (3.55, "pfhxs", "Hx", "6 carbon", "S", "sulfonic acid"), (1.2, "pfoa", "O", "8 carbon", "A", "carboxylic acid")):
        for x, big, small, w in ((1.0, "PF", "perfluoro", 1.7), (2.85, mid, count, 1.7), (5.0, end, group, 2.3)):
            card(c, x - w / 2, y - 0.62, x + w / 2, y + 0.62)
            words(c, x, y + 0.22, rf"\textbf{{{big}}}", STUFF)
            words(c, x, y - 0.3, small, size=FINE)
        formula(c, name, 9.9, y, 0.62)


@figure("e2-11-fluorine-coat", size=(FULL, 2.4), kind="molecule-3d",
        alt="Two chains with their atoms at full size. Left octane: dark carbon atoms are seen between small white hydrogen atoms. Right PFOS: larger green fluorine atoms lie close together around the chain and hide the carbon, and at the end stands a group with sulfur and oxygen.")
def coat(c):
    page(c, FULL, 2.4)
    bulk(c, "octane", 3.1, 3.1, 0.4, 0, 0)
    bulk(c, "pfos", 9.7, 3.1, 0.4, 0, 0)
    words(c, 3.1, 0.45, "with hydrogen: octane", INK)
    words(c, 9.7, 0.45, "with fluorine: PFOS", INK)


@figure("e2-11-problem-new-molecule", size=(FULL, 2.5), kind="structure",
        alt="Three skeletal formulas. A: a chain of eight carbon atoms with fluorine on seven of them and a carboxylic acid at the end. B: a shorter chain with fluorine, with an oxygen atom between two carbon atoms, and a carboxylic acid. C: a chain of twelve carbon atoms without fluorine, then an oxygen atom, then sulfur with three oxygen atoms, one with a minus sign.")
def new(c):
    page(c, FULL, 2.5)
    for x, y, name, said, b in ((3.9, 4.8, "pfoa", "A", 0.62), (10.7, 4.6, "hfpo-da", "B", 0.62), (7.0, 1.2, "dodecyl-sulfate", "C", 0.68)):
        d = formula(c, name, x, y, b)
        words(c, d.box[0] - 0.35, np.mean([d.box[1], d.box[3]]) + 0.6, rf"\textbf{{{said}}}")
