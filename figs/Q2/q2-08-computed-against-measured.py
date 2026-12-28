"""Q2, Chapter 8, fig:sur-computed-against-measured. Computed against measured Gibbs energies of hydration, from data/Q2/hydration-12."""
from _q2_08 import FORCE, FULL, by_others, TEN, figure, frame, lines, page, rows


@figure("q2-08-computed-against-measured", size=(FULL, 3.5), kind="graph", 
        alt="A square graph with the measured Gibbs energy of hydration across and the computed one up, both from −50 to 15 kJ/mol, and a diagonal line. Ten triangles for the full box. Methane, butane, benzene, toluene, ethanal and acetone lie close to the line. Dimethyl ether and acetamide lie a little above it, and methanol and ethanol lie 6.7 above it.")
def chart(c):
    page(c, FULL, 3.5)
    m = {r["molecule"]: float(r["measured_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    d = {r["molecule"]: float(r["moving_water_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    f = frame(c, (-50, 15), (-50, 15), (1.5, 1.25, 8.4, 8.15))
    t = (-50, -40, -30, -20, -10, 0, 10)
    f.axes("", "", xticks=t, yticks=t, over=0)
    c.path([f(-50, -50), f(15, 15)], color="ink", width=1.0)
    for n in TEN:
        by_others(c, f(m[n], d[n]), FORCE)
        print(n, m[n], d[n], "error %.1f" % (d[n] - m[n]))
    e = [d[n] - m[n] for n in TEN]
    print("mean %.2f mean size %.2f" % (sum(e) / 10, sum(map(abs, e)) / 10))
    for n, dx, dy, side in (("acetamide", 0.15, -0.1, "right"), ("methanol, ethanol", -0.15, 0.0, "left"), ("dimethyl ether", -0.15, 0.1, "left"), ("ethanal, acetone", 0.2, -0.12, "right"), ("benzene, toluene", 0.15, -0.12, "right"), ("methane, butane", 0.2, -0.2, "right")):
        k = n.split(", ")[0]
        q = f(m[k], d[k])
        lines(c, q[0] + (dx if side == "right" else -0.15), q[1] + dy, n, pos=side, size="footnotesize")
    lines(c, 4.95, 0.4, "measured, kJ/mol")
    lines(c, 0.3, 8.6, "computed, kJ/mol", pos="right", size="footnotesize", color="muted")
    by_others(c, (9.2, 5.9), FORCE)
    lines(c, 9.5, 5.9, "full box, fixed charges", pos="right", color=FORCE)
    lines(c, 9.1, 4.9, "above the line:", "computed too weak", pos="right", color="muted", size="footnotesize", step=0.38)
