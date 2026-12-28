"""Q2, Chapter 8, fig:sur-errors-by-kind. The errors of SMD for ten molecules, sorted by what they do with water, from data/Q2/hydration-12."""
from _q2_08 import FULL, HYBRID, card, computed, figure, frame, lines, num, page, rows

KINDS = [("no partner", ["methane", "butane", "benzene", "toluene"]), ("one side only", ["dimethyl ether", "ethanal", "acetone"]), ("both sides", ["methanol", "ethanol", "acetamide"])]


@figure("q2-08-errors-by-kind", size=(FULL, 3.1), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.1)
    m = {r["molecule"]: float(r["measured_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    d = {r["molecule"]: float(r["sum_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "models.csv") if r["model"] == "SMD"}
    e = {n: d[n] - m[n] for _, k in KINDS for n in k}
    high, low = 5 * (int(max(*e.values(), 4) // 5) + 1), 5 * (int(min(*e.values(), -4) // 5))
    f = frame(c, (0, 12), (low, high), (1.5, 0.6, 13.1, 6.7))
    f.axes("", "", xticks=(), yticks=range(low, high + 1, 5), over=0)
    c.segment(f(0, 0), f(12, 0), color="ink", width=1.0)
    x = 0.0
    for i, (name, who) in enumerate(KINDS):
        w = {4: 4.7, 3: 3.6}[len(who)]
        lines(c, f(x + w / 2, 0)[0], 7.1, name, color="muted")
        if i:
            c.segment(f(x, low), f(x, high), color="light", width=0.8)
        for j, n in enumerate(sorted(who, key=lambda n: e[n])):
            p = f(x + (j + 0.5) * w / len(who), e[n])
            c.segment((p[0], f(0, 0)[1]), p, color=HYBRID, width=0.9)
            computed(c, p, HYBRID, r=2.6)
            c.text(p, r"\strut " + n, pos="above" if e[n] > 0 else "below", gap=4, size="footnotesize")
        print(name, "mean %.1f" % (sum(e[n] for n in who) / len(who)), {n: round(e[n], 1) for n in who})
        x += w
    lines(c, 0.2, 7.6, "computed minus measured, kJ/mol", pos="right", size="footnotesize", color="muted")
