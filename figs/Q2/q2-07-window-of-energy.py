"""Q2, Chapter 7, fig:cnf-window. Eleven shapes of alanine, MMFF94 against GFN2-xTB. Data: data/Q2/alanine-shapes, cheap.csv."""
from _q2_07 import CHEAP, EXACT, FIELD, FILL, FULL, INK, XTB, computed, dashes, figure, graph, lines, page, tint, words

SIDE = {1: "right", 2: "above", 3: "left", 4: "right", 5: "above", 6: "right", 7: "above", 8: "right", 9: "above", 10: "above", 11: "above"}


@figure("q2-07-window-of-energy", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A graph with the energy by MMFF94 from 0 to 60 kJ/mol to the right and the energy by GFN2-xTB from 0 to 35 upwards, with a circle for each of eleven shapes. A shaded strip from 0 to 12 holds only shapes 1 and 2, at 10.3 and 12.6 upwards. Shape 4, the lowest one by GFN2-xTB, lies at 17.3 to the right. A dashed line at 27 to the right has shapes 3 to 8 before it.")
def window(c):
    page(c, FULL, 3.3)
    f = graph(c, (1.0, 1.15, 12.6, 7.45), (-1, 60), (-1.5, 36), range(0, 61, 10), range(0, 36, 5), "energy by MMFF94, kJ/mol", "energy by GFN2-xTB, kJ/mol")
    a, b = f(-1, -1.5), f(12, 36)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(FIELD, 0.86), layer=FILL)
    dashes(c, (b[0], a[1]), b, color=FIELD)
    lines(c, *f(5.5, 33.6), "window of", "12 kJ/mol", color=FIELD)
    dashes(c, f(27.4, -1.5), f(27.4, 36), color=XTB)
    lines(c, *f(28.4, 30.2), "window of 27 kJ/mol", pos="right", gap=0, color=XTB)
    keep = sorted(s for s, v in CHEAP.items() if v[1] < 10)
    assert max(CHEAP[s][0] for s in keep) < 27.4 and [s for s, v in CHEAP.items() if v[0] < 12] == [1, 2]
    computed(c, [f(v[0], v[1]) for v in CHEAP.values()], color=INK, r=0.1)
    computed(c, [f(*CHEAP[4][:2])], color=EXACT, r=0.13)
    for s, v in CHEAP.items():
        words(c, *f(v[0], v[1]), str(s), pos=SIDE[s], gap=4, color=EXACT if s == 4 else INK)
