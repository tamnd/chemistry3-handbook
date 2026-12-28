"""Q2, Chapter 8, fig:sur-check-which-side. Four molecules with their measured values, from data/Q2/hydration-12."""
from _q2_08 import FULL, card, figure, lines, middle, num, page, rows, structure

WHO = [("methane", 0.95, 25, 15), ("toluene", 0.46, 0, 60), ("methanol", 0.9, 65, 15), ("acetamide", 0.66, 0, 10)]


@figure("q2-08-check-which-side", size=(FULL, 1.75), kind="structure", alt="TODO")
def chart(c):
    page(c, FULL, 1.75)
    m = {r["molecule"]: float(r["measured_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    p = {(r["molecule"], r["model"]): float(r["sum_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "models.csv")}
    for i, (n, s, turn, tilt) in enumerate(WHO):
        x = 0.1 + 3.34 * i
        card(c, x, 0.1, x + 3.2, 4.35)
        middle(c, structure(f"structures/{n}.yaml"), turn, tilt, s, (x + 1.6, 2.7))
        lines(c, x + 1.6, 1.1, n)
        lines(c, x + 1.6, 0.5, num(m[n], 1) + " kJ/mol")
        print(n, m[n], "electric part", p[n, "PCM"], "too", "low" if p[n, "PCM"] < m[n] else "high")
