"""Q2, Chapter 2, fig:lev-three-views. Ethanol as a liquid, as a molecule and as many numbers. Data: data/Q2/methods-15, energies.csv."""
from _q2_02 import COLOUR, FORCE, FULL, INK, STRUT, card, figure, level, molecule, num, page, structure, tint
from _q2_02_shop import shop

TAKEN = (("HF", "sto-3g"), ("HF", "def2-tzvp"), ("PBE", "def2-tzvp"), ("B3LYP", "def2-tzvp"), ("wB97X-V", "def2-tzvp"), ("MP2", "cc-pvtz"), ("CCSD(T)", "cc-pvtz"))


@figure("q2-02-three-views-one-molecule-many-numbers", size=(FULL, 2.5), kind="drawing",
        alt="Three pictures side by side. A closed bottle half full of a clear liquid, with the label ethanol and the sign for flammable. A model of the molecule with two carbon atoms, one oxygen atom and six hydrogen atoms. "
            "A list with seven methods and seven different total energies in hartree.")
def views(c):
    page(c, FULL, 2.5)
    for x, w in ((1.6, "you see"), (5.1, "it is made of"), (10.3, "a method gives")):
        c.text((x, 6.0), STRUT + w, color="muted")
    c.polygon([(0.75, 0.9), (2.45, 0.9), (2.45, 3.0), (0.75, 3.0)], color=None, fill=tint("#1D4ED8", 0.88))
    c.path([(1.3, 5.0), (1.3, 4.4), (0.75, 3.9), (0.75, 0.9), (2.45, 0.9), (2.45, 3.9), (1.9, 4.4), (1.9, 5.0)], color=INK, width=1.2)
    c.polygon([(1.2, 4.9), (2.0, 4.9), (2.0, 5.35), (1.2, 5.35)], color=INK, fill=tint(INK, 0.6), width=1.0)
    card(c, 0.85, 1.25, 2.35, 2.55, color="muted", fill="white", r=0.05)
    c.text((1.6, 2.25), STRUT + "ethanol", size="small")
    c.polygon([(1.6, 1.98), (1.92, 1.66), (1.6, 1.34), (1.28, 1.66)], color="#BE123C", fill="white", width=1.1)
    c.polygon([(1.6, 1.85), (1.72, 1.63), (1.67, 1.52), (1.53, 1.52), (1.48, 1.63)], color=None, fill=FORCE)
    molecule(c, structure("structures/ethanol.yaml"), turn=20, tilt=15, scale=0.78, at=(5.1, 3.1))
    c.text((5.1, 0.9), STRUT + "nine atoms, one shape", size="small")
    b = shop()
    for i, key in enumerate(TAKEN):
        y = 5.2 - 0.62 * i
        c.text((7.7, y), STRUT + level(*key), pos="right", gap=0, color=COLOUR[key[0]])
        c.text((13.2, y), STRUT + num(b[key]["energy"]["ethanol"], 5) + " $E_\\mathrm{h}$", pos="left", gap=0)
        c.segment((7.7, y - 0.31), (13.2, y - 0.31), color="light", width=0.7)
    c.text((10.45, 0.72), STRUT + "one molecule has one energy", size="small", color="muted")
