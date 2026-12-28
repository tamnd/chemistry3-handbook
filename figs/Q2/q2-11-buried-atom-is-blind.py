"""Q2, Chapter 11, fig:chg-buried. Propane, and what the fit to the field notices."""

from _q2_11 import FIELD, FULL, GREY, MAIN, MARK, WARN, atoms, dist, look, np, our, page, rect, sticks, words

from chb.figlib import figure


@figure("q2-11-buried-atom-is-blind", size=(FULL, 2.4), kind="graph",
        alt="Left propane with its three carbon atoms, the middle one marked. Right horizontal bars for the end carbon, the middle carbon, a hydrogen of the end and a hydrogen "
            "of the middle. The bar of the middle carbon atom is the shortest.")
def fig(c):
    page(c, FULL, 2.4)
    a = atoms("propane")
    mid = min((i for i, (s, _) in enumerate(a) if s == "C"), key=lambda i: sum(dist(a[i][1], p) for s, p in a if s == "C"))
    middle = np.mean([p for s, p in a if s == "C"], axis=0)
    spot = sticks(c, "propane", (2.75, 3.2), 0.95, look(24, 14), middle, r=0.32, names=True, width=2.0)
    c.circle(spot[mid], 0.5, color=WARN, width=1.6, layer=MARK)
    r = {int(x["atom"]) - 1: float(x["misfit_when_moved_by_0.1_e"]) - float(x["misfit_kJ_per_mol_e"]) for x in our("fit") if x["structure"] == "propane" and x["set"] == MAIN}
    on = {i: min((j for j, (s, _) in enumerate(a) if s == "C"), key=lambda j: dist(a[i][1], a[j][1])) for i in range(len(a))}
    group = {"carbon, middle": [mid], "carbon, end": [i for i, (s, _) in enumerate(a) if s == "C" and i != mid],
             "hydrogen, middle": [i for i, (s, _) in enumerate(a) if s == "H" and on[i] == mid], "hydrogen, end": [i for i, (s, _) in enumerate(a) if s == "H" and on[i] != mid]}
    v = {k: sum(r[i] for i in g) / len(g) for k, g in group.items()}
    top = max(v.values())
    for i, (k, d) in enumerate(v.items()):
        y = 4.8 - 0.95 * i
        words(c, 8.4, y, k, pos="left")
        color = WARN if k == "carbon, middle" else FIELD
        rect(c, 8.55, y - 0.25, 8.55 + 3.7 * d / top, y + 0.25, color=color, fill=color, k=0.7, width=0.9)
        words(c, 8.7 + 3.7 * d / top, y, f"{d:.1f}", pos="right", gap=0)
    c.segment((8.55, 1.55), (8.55, 5.25), color=GREY, width=0.7)
    words(c, 9.6, 0.85, "misfit that it adds, kJ/mol for one $e$")
    assert min(v, key=v.get) == "carbon, middle"
