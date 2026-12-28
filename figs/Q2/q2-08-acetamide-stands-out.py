"""Q2, Chapter 8, fig:sur-acetamide. Gibbs energies of hydration against the number of hydrogen bonds, from data/Q2/hydration-12."""
from _q2_08 import FULL, HYBRID, computed, figure, frame, lines, measured, page, rows

# hydrogen bonds that the molecule can take (two for each oxygen atom) and give (one for each H at oxygen or nitrogen)
BONDS = {"methane": 0, "butane": 0, "benzene": 0, "toluene": 0, "dimethyl ether": 2, "ethanal": 2, "acetone": 2, "methanol": 3, "ethanol": 3, "acetamide": 4}


@figure("q2-08-acetamide-stands-out", size=(FULL, 3.2), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.2)
    m = {r["molecule"]: float(r["measured_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    d = {r["molecule"]: float(r["sum_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "models.csv") if r["model"] == "SMD"}
    f = frame(c, (-0.5, 5), (-50, 15), (1.5, 1.2, 12.9, 7.2))
    f.axes("", "", xticks=(0, 1, 2, 3, 4), yticks=(-50, -40, -30, -20, -10, 0, 10), over=0)
    c.segment(f(-0.5, 0), f(5, 0), color="muted", width=0.8)
    for k in sorted(set(BONDS.values())):
        who = [n for n in BONDS if BONDS[n] == k]
        print(k, "measured %.1f computed %.1f" % (sum(m[n] for n in who) / len(who), sum(d[n] for n in who) / len(who)))
        for n in who:
            measured(c, f(k - 0.06, m[n]), r=2.4)
            computed(c, f(k + 0.06, d[n]), HYBRID, r=2.4)
    for n, x, y in (("methane, butane", 0, 8.4), ("benzene, toluene", 0, -3.8), ("dimethyl ether", 2, -8), ("ethanal, acetone", 2, -15.3), ("methanol, ethanol", 3, -21), ("acetamide", 4, -40.6)):
        c.text(f(x + 0.13, y), r"\strut " + n, pos="right", gap=2, size="footnotesize")
    lines(c, 7.2, 0.4, "hydrogen bonds that the molecule can take or give")
    lines(c, 0.3, 7.75, "Gibbs energy of hydration, kJ/mol", pos="right", size="footnotesize", color="muted")
    measured(c, (2.0, 2.1), r=2.4)
    lines(c, 2.2, 2.1, "measured", pos="right")
    computed(c, (2.0, 1.6), HYBRID, r=2.4)
    lines(c, 2.2, 1.6, "SMD", pos="right", color=HYBRID)
