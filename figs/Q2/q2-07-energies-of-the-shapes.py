"""Q2, Chapter 7, fig:cnf-energies. The shapes of alanine by three methods, counted from shape I (our number 4). Data: data/Q2/alanine-shapes, cheap.csv, energies.csv and study.csv."""
from _q2_07 import CHEAP, EXACT, FULL, GREY, HARTREE, HYBRID, INK, XTB, computed, data, figure, graph, page, triangle, words

ORDER = ((4, "I", "I"), (3, "III", "III"), (8, "I′", "I'"), (7, "7", None), (1, "II", "II"), (2, "IIa", "IIm"), (5, "5", None), (10, "10", None), (9, "9", None))


@figure("q2-07-energies-of-the-shapes", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="For each shape of alanine the energy above shape I by GFN2-xTB in teal, B3LYP-D4 in blue and MP2 in red, with a black triangle for the study of 2023 where it has the same shape. For shapes II and IIa the teal circles stand at 10 and 13 kJ/mol, and the marks of the better methods lie far lower, near the triangles.")
def energies(c):
    page(c, FULL, 3.4)
    f = graph(c, (1.0, 1.4, 12.9, 7.4), (0.4, 9.6), (-5, 37), [], range(0, 36, 5), "", "energy above shape I, kJ/mol")
    c.segment(f(0.4, 0), f(9.6, 0), color=INK, width=1.0)
    got = {int(r["shape"]): r for r in data("alanine-shapes", "energies")}
    study = {r["shape"]: 0.01196266 * float(r["E_ChS_cm1"]) for r in data("alanine-shapes", "study")}
    for k, (s, name, other) in enumerate(ORDER):
        x = k + 1
        words(c, *f(x, -7.2), name)
        computed(c, [f(x - 0.24, CHEAP[s][1])], color=XTB)
        if s in got:
            for key, col, d in (("B3LYP_D4_def2_TZVP_Eh", HYBRID, -0.08), ("MP2_def2_TZVP_Eh", EXACT, 0.08)):
                computed(c, [f(x + d, HARTREE * (float(got[s][key]) - float(got[4][key])))], color=col)
        if other:
            triangle(c, f(x + 0.24, study[other]))
    words(c, *f(5, -9.9), "shape", color=GREY)
    for k, (name, col) in enumerate((("GFN2-xTB", XTB), ("B3LYP-D4", HYBRID), ("MP2", EXACT))):
        computed(c, [f(0.8, 33 - 4 * k)], color=col)
        words(c, *f(1.0, 33 - 4 * k), name, pos="right", gap=0, color=col)
    triangle(c, f(0.8, 21))
    words(c, *f(1.0, 21), "study of 2023", pos="right", gap=0)
