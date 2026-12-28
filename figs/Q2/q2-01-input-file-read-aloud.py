"""Q2, Chapter 1, fig:pln-input. The input file behind -76.02677 with a note at each line."""
from _q2_01 import BACK, FORCE, FULL, STRUT, card, figure, page, tint

FILE = (("from pyscf import gto, scf", "take two parts of the program", 0), ('water = gto.M(atom="""', "the molecule begins", 0), ("O  0.0000  0.0000  0.0000", "1  places of the nuclei", 1),
        ("H  0.7572  0.0000  0.5865", "", 1), ('H -0.7572  0.0000  0.5865""",', "", 1), ('    basis="cc-pvdz",', "2  the set of functions", 2), ("    charge=0, spin=0)", "3  charge, 4  unpaired electrons", 3),
        ("run = scf.RHF(water)", "5  the method", 4), ("run.kernel()", "now compute", 0), ("print(run.e_tot)", "print one number", 0))


@figure("q2-01-input-file-read-aloud", size=(FULL, 2.8), kind="drawing",
        alt="A file of ten lines on the left and a note beside each line on the right. Five decisions have numbers and an orange ground: the places of the three nuclei, the set of functions cc-pVDZ, the charge 0, the number of unpaired electrons 0, "
            "and the method RHF. The other lines only load the program, start it and print the energy.")
def read(c):
    page(c, FULL, 2.8)
    card(c, 0.15, 0.2, 7.0, 6.95, color="ink", fill="white", width=1.0)
    for i, (code, note, kind) in enumerate(FILE):
        y = 6.55 - 0.66 * i
        if kind:
            c.polygon([(0.18, y - 0.31), (6.97, y - 0.31), (6.97, y + 0.31), (0.18, y + 0.31)], color=None, fill=tint(FORCE, 0.85), layer=BACK)
        code = code.replace("    ", r"\ \ \ \ ").replace("  ", r"\ \ ").replace("_", r"\_").replace('"', r"\textquotedbl{}")
        c.text((0.75, y), STRUT + r"\texttt{%s}" % code, pos="right", gap=0)
        c.text((0.6, y), STRUT + str(i + 1), pos="left", gap=0, color="muted")
        if note:
            c.text((7.6, y - (0.0 if i != 2 else 0.66)), STRUT + note, pos="right", gap=0, color=FORCE if kind else "muted")
    c.path([(7.15, 6.55 - 1.32 + 0.28), (7.35, 6.55 - 1.32 + 0.28), (7.35, 6.55 - 2.64 - 0.28), (7.15, 6.55 - 2.64 - 0.28)], color=FORCE, width=1.0)
