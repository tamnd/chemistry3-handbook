"""Q2, Chapter 7, fig:cnf-four-methods. The turn of butane by four methods and the curve fitted to measurements. Data: data/Q2/butane-turn, cheap.csv and good.csv."""
from _q2_07 import EXACT, FIELD, FULL, HARTREE, HYBRID, INK, XTB, computed, data, figure, fitted, graph, held, np, page, through, words


@figure("q2-07-butane-by-four-methods", size=(FULL, 3.6), aspect="auto", kind="energy-profile",
        alt="A graph with the angle of the middle bond of butane from 0 to 180 degrees and the energy above anti from 0 to 26 kJ/mol. A black line falls from 17 at 0 degrees to 3 at 60, climbs to 15 at 120 and falls to 0 at 180. Marks of four methods stand near it: orange squares for MMFF94, teal circles for GFN2-xTB, blue circles for B3LYP-D4 and red circles for MP2. They spread by several kJ/mol on the hills and by about one in the valley.")
def four(c):
    page(c, FULL, 3.6)
    f = graph(c, (1.0, 1.15, 9.9, 8.2), (0, 180), (0, 26), range(0, 181, 30), range(0, 26, 5), "angle of the middle bond, degrees", "energy above anti, kJ/mol")
    through(c, f, [(a, fitted(a)) for a in np.linspace(0, 180, 181)], color=INK, width=1.8)
    computed(c, [f(a, e) for a, e in held("MMFF94") if a >= 0], color=FIELD, square=True)
    computed(c, [f(a, e) for a, e in held("GFN2") if a >= 0], color=XTB)
    good = data("butane-turn", "good")
    zero = next(r for r in good if float(r["angle_deg"]) > 170)
    for k, col, r in (("B3LYP_D4_Eh", HYBRID, 0.12), ("MP2_Eh", EXACT, 0.12)):
        computed(c, [f(float(v["angle_deg"]), HARTREE * (float(v[k]) - float(zero[k]))) for v in good], color=col, r=r)
    for k, (name, col, sq) in enumerate((("MMFF94", FIELD, True), ("GFN2-xTB", XTB, False), ("B3LYP-D4", HYBRID, False), ("MP2", EXACT, False))):
        computed(c, [(10.45, 7.2 - 0.65 * k)], color=col, square=sq)
        words(c, 10.75, 7.2 - 0.65 * k, name, pos="right", gap=0, color=col)
    c.segment((10.25, 4.6), (10.65, 4.6), color=INK, width=1.8)
    words(c, 10.75, 4.6, "from measurements", pos="right", gap=0)
