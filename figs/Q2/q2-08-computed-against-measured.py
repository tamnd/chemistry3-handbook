"""Q2, Chapter 8, fig:sur-computed-against-measured. Computed against measured Gibbs energies of hydration, from data/Q2/hydration-12."""
from _q2_08 import FULL, HF, HYBRID, TEN, computed, figure, frame, lines, page, rows


@figure("q2-08-computed-against-measured", size=(FULL, 3.5), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.5)
    m = {r["molecule"]: float(r["measured_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    d = {(r["molecule"], r["model"]): float(r["sum_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "models.csv")}
    f = frame(c, (-50, 15), (-50, 15), (1.5, 1.25, 8.4, 8.15))
    t = (-50, -40, -30, -20, -10, 0, 10)
    f.axes("", "", xticks=t, yticks=t, over=0)
    c.path([f(-50, -50), f(15, 15)], color="ink", width=1.0)
    for n in TEN:
        c.segment(f(m[n], d[n, "PCM"]), f(m[n], d[n, "SMD"]), color="light", width=0.8)
        a = f(m[n], d[n, "PCM"])
        c.polygon([(a[0] - 0.08, a[1] - 0.08), (a[0] + 0.08, a[1] - 0.08), (a[0] + 0.08, a[1] + 0.08), (a[0] - 0.08, a[1] + 0.08)], color=HF, fill="white", width=1.0)
        computed(c, f(m[n], d[n, "SMD"]), HYBRID, r=2.6)
        print(n, m[n], d[n, "PCM"], d[n, "SMD"], "errors %.1f %.1f" % (d[n, "PCM"] - m[n], d[n, "SMD"] - m[n]))
    for x in ("PCM", "SMD"):
        e = [d[n, x] - m[n] for n in TEN]
        print(x, "mean %.2f mean size %.2f" % (sum(e) / 10, sum(map(abs, e)) / 10))
    lines(c, 4.95, 0.4, "measured, kJ/mol")
    lines(c, 0.3, 8.6, "computed, kJ/mol", pos="right", size="footnotesize", color="muted")
    computed(c, (9.2, 7.3), HYBRID, r=2.6)
    lines(c, 9.5, 7.3, "SMD, both parts", pos="right", color=HYBRID)
    c.polygon([(9.12, 6.62), (9.28, 6.62), (9.28, 6.78), (9.12, 6.78)], color=HF, fill="white", width=1.0)
    lines(c, 9.5, 6.7, "PCM, electric part only", pos="right", color=HF)
    lines(c, 9.1, 5.7, "above the line:", "computed too weak", pos="right", color="muted", size="footnotesize", step=0.38)
