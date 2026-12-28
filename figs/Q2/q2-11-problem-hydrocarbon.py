"""Q2, Chapter 11, fig:chg-problem-propane. Propane and its charges by six rows."""

from _q2_11 import FULL, GREY, HYBRID, RULES, RULE_NAME, SMALL, atoms, charges, dist, grid_table, look, np, page, sticks, true_minus, words

from chb.figlib import figure


@figure("q2-11-problem-hydrocarbon", size=(FULL, 2.6), kind="structure",
        alt="Left propane with two end carbon atoms and a middle one. Right a table with six rows and four columns of charges, for the middle and the end carbon atoms and for the hydrogen "
            "atoms on each. The numbers of the carbon atoms differ in sign and in size from row to row.")
def fig(c):
    page(c, FULL, 2.6)
    a = atoms("propane")
    mid = min((i for i, (s, _) in enumerate(a) if s == "C"), key=lambda i: sum(dist(a[i][1], p) for s, p in a if s == "C"))
    middle = np.mean([p for s, p in a if s == "C"], axis=0)
    spot = sticks(c, "propane", (2.15, 3.5), 0.78, look(24, 14), middle, r=0.28, names=True, width=2.0)
    words(c, spot[mid][0], 1.55, "middle", size=SMALL)
    on = {i: min((j for j, (s, _) in enumerate(a) if s == "C"), key=lambda j: dist(a[i][1], a[j][1])) for i in range(len(a))}
    def four(q):
        g = [[mid], [i for i, (s, _) in enumerate(a) if s == "C" and i != mid], [i for i, (s, _) in enumerate(a) if s == "H" and on[i] == mid], [i for i, (s, _) in enumerate(a) if s == "H" and on[i] != mid]]
        return [true_minus(sum(q[i] for i in k) / len(k), plus=True) for k in g]
    r = [[RULE_NAME[n], *four(charges("propane", n))] for n in RULES]
    r.append(["others, field", "+0.20", "$-0.40$", "0.00", "+0.10"])
    t = grid_table(c, r, ["rule", "C, middle", "C, end", "H, middle", "H, end"], [2.6, 1.65, 1.55, 1.7, 1.5], (4.4, 6.3), height=0.84, color=GREY)
    t.tint(row=5, color=HYBRID, k=0.93)
