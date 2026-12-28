"""Q2, Chapter 7, fig:cnf-energies. The shapes of alanine by two cheap methods, counted from shape I (our number 4). Data: data/Q2/alanine-shapes, cheap.csv and study.csv."""
from _q2_07 import CHEAP, FIELD, FULL, GREY, INK, XTB, computed, data, figure, graph, page, triangle, words

ORDER = ((4, "I", "I"), (3, "III", "III"), (8, "I′", "I'"), (7, "7", None), (1, "II", "II"), (2, "IIa", "IIm"), (5, "5", None), (10, "10", None), (9, "9", None))


@figure("q2-07-energies-of-the-shapes", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="For each of nine shapes of alanine the energy above shape I, by MMFF94 as an orange square and by GFN2-xTB as a teal circle, with a black triangle for the study of 2023 where it has the same shape. For III and I′ the circles and the triangles lie together near 5 kJ/mol. For II and IIa the squares lie at −17, the circles at 10 and 13, and the triangles near zero.")
def energies(c):
    page(c, FULL, 3.4)
    f = graph(c, (1.0, 1.4, 12.9, 7.4), (0.4, 9.6), (-22, 37), [], range(-20, 36, 10), "", "energy above shape I, kJ/mol")
    c.segment(f(0.4, 0), f(9.6, 0), color=INK, width=1.0)
    study = {r["shape"]: 0.01196266 * float(r["E_ChS_cm1"]) for r in data("alanine-shapes", "study")}
    for k, (s, name, other) in enumerate(ORDER):
        x = k + 1
        words(c, f(x, 0)[0], 1.05, name)
        computed(c, [f(x - 0.2, CHEAP[s][0] - CHEAP[4][0])], color=FIELD, square=True)
        computed(c, [f(x, CHEAP[s][1] - CHEAP[4][1])], color=XTB)
        if other:
            triangle(c, f(x + 0.2, study[other]))
    words(c, f(5, 0)[0], 0.5, "shape", color=GREY)
    computed(c, [f(0.8, 33)], color=FIELD, square=True)
    words(c, *f(1.0, 33), "MMFF94", pos="right", gap=0, color=FIELD)
    computed(c, [f(0.8, 27.5)], color=XTB)
    words(c, *f(1.0, 27.5), "GFN2-xTB", pos="right", gap=0, color=XTB)
    triangle(c, f(0.8, 22))
    words(c, *f(1.0, 22), "study of 2023", pos="right", gap=0)
