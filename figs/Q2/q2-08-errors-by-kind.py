"""Q2, Chapter 8, fig:sur-errors-by-kind. The errors of the full box for ten molecules, sorted by what they do with water, from data/Q2/hydration-12."""
from _q2_08 import FORCE, FULL, by_others, figure, frame, lines, num, page, rows

KINDS = [("no partner", ["methane", "butane", "benzene", "toluene"]), ("one side only", ["dimethyl ether", "ethanal", "acetone"]), ("both sides", ["methanol", "ethanol", "acetamide"])]


@figure("q2-08-errors-by-kind", size=(FULL, 3.1), kind="graph", 
        alt="A graph of errors, computed minus measured, in three columns, from −5 to 10 kJ/mol. All ten points are above zero. No partner: benzene 0.4, toluene 0.5, methane 1.9, butane 2.1. One side only: ethanal 0.5, acetone 1.2, dimethyl ether 4.4. Both sides: acetamide 3.7, methanol and ethanol 6.7.")
def chart(c):
    page(c, FULL, 3.1)
    m = {r["molecule"]: float(r["measured_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    d = {r["molecule"]: float(r["moving_water_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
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
            c.segment((p[0], f(0, 0)[1]), p, color=FORCE, width=0.9)
            by_others(c, p, FORCE)
            c.text((p[0] + {"methanol": -0.15, "ethanol": 0.2, "dimethyl ether": -0.3, "acetamide": 0.1}.get(n, 0), p[1] ), r"\strut " + n, pos="above" if e[n] > 0 else "below", gap=5, size="footnotesize")
        print(name, "mean %.1f" % (sum(e[n] for n in who) / len(who)), {n: round(e[n], 1) for n in who})
        x += w
    lines(c, 0.2, 7.6, "computed minus measured, kJ/mol", pos="right", size="footnotesize", color="muted")
