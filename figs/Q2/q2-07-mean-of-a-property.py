"""Q2, Chapter 7, fig:cnf-mean-dipole. The dipole moment and the energy of each shape of alanine; the area of a circle is the share at 298.15 K, two copies for each shape. Data: data/Q2/alanine-shapes."""
from _q2_07 import EXACT, FULL, GREY, HARTREE, HYBRID, data, figure, graph, page, shares, sqrt, tint, words

NAME = {4: "I", 3: "III", 8: "I′", 1: "II", 2: "IIa"}


@figure("q2-07-mean-of-a-property", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A graph with the energy of the shapes of alanine to the right and the dipole moment upwards. The largest circles, for the lowest shapes, stand at different dipole moments. Shapes with a high energy have a large dipole moment and tiny circles. A dashed red line marks the mean.")
def mean(c):
    page(c, FULL, 3.2)
    rows = [(int(r["shape"]), HARTREE * float(r["B3LYP_D4_def2_TZVP_Eh"]), float(r["dipole_D"])) for r in data("alanine-shapes", "energies")]
    low = min(r[1] for r in rows)
    w = shares([(1, e - low) for _, e, _ in rows])
    f = graph(c, (1.0, 1.15, 12.6, 7.1), (-2, 32), (0, 7), range(0, 31, 5), range(8), "energy, kJ/mol", "dipole moment, D")
    m = sum(a * r[2] for a, r in zip(w, rows))
    c.segment(f(-2, m), f(32, m), color=EXACT, width=1.3, dash="dashed")
    words(c, *f(31.5, m + 0.28), f"mean: {m:.1f} D", pos="left", gap=0, color=EXACT)
    for a, (s, e, d) in sorted(zip(w, rows), reverse=True):
        x, y = f(e - low, d)
        r = max(0.045, 1.0 * sqrt(a))
        c.circle((x, y), r, color=HYBRID, fill=tint(HYBRID, 0.7), width=1.0)
        words(c, x + r + 0.12, y, NAME.get(s, str(s)), pos="right", gap=0, color=GREY)
