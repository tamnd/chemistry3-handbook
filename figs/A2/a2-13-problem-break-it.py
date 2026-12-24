"""A2, Chapter 13, fig:wrg-broken. A closed file with seven carbon lines and the structure on its cover."""

from _a2_13 import CARBON, FULL, STRUT, figure, file, molecules, np, page, stamp


@figure("a2-13-problem-break-it", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Left, a carbon spectrum from 220 to 0 ppm with seven lines at 207, 173, 61, 38, 30, 28 and 14. Right, a closed file with the formula "
            "C7H12O3 on its tab and the skeletal formula of a ring of five with one oxygen atom that carries an ethyl ester. A stamp says closed.")
def problem_break_it(c):
    page(c, FULL, 2.6)
    x = lambda v: 0.5 + 7.2 * (220 - v) / 220
    y0 = 1.3
    c.segment((0.3, y0), (7.9, y0), color="ink", width=0.7)
    for t in range(200, -1, -50):
        c.segment((x(t), y0), (x(t), y0 - 0.1), color="ink", width=0.7)
        c.text((x(t), y0 - 0.35), STRUT + str(t), size="footnotesize")
    for v, up in ((207, 0), (173, 0), (61, 0), (38, 0), (30, 0.42), (28, 0), (14, 0)):
        c.segment((x(v), y0), (x(v), y0 + 2.9), color=CARBON, width=1.6)
        c.text((x(v) - (0.12 if v == 30 else 0), y0 + 3.15 + up), STRUT + str(v), size="footnotesize")
    c.text((4.1, 0.4), STRUT + "shift of the carbon in ppm")
    file(c, 8.5, 0.5, 4.8, 4.9, r"C$_7$H$_{12}$O$_3$", tab=1.9)
    mol = molecules.structure("structures/ethyl-oxolane-2-carboxylate.yaml")
    xy = np.asarray(mol.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    molecules.skeletal(c, mol, at=tuple(np.array([10.9, 3.5]) + 0.8 * (xy[0] - mid)), bond=0.8)
    stamp(c, 10.9, 1.2, "closed")
