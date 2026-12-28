"""Q2, Chapter 8, fig:sur-shapes-of-six. Four shapes of a chloride ion with six water molecules, from data/Q2/ion-and-waters."""
from _q2_08 import FULL, INK, cluster, figure, lines, num, page, rows

VIEWS = {1: (20, 20), 2: (20, 20), 3: (20, 20), 4: (20, 20)}


@figure("q2-08-shapes-of-six-waters", size=(FULL, 2.2), kind="molecule-3d", alt="TODO")
def chart(c):
    page(c, FULL, 2.2)
    above = {r["shape"]: float(r["above_lowest_kJ_per_mol"]) for r in rows("Q2", "ion-and-waters", "extract", "shapes.csv") if r["waters"] == "6"}
    print(len(above), "shapes, within 5 kJ/mol:", sum(v < 5 for v in above.values()), "first ones", list(above.values())[:8])
    for k in range(1, 5):
        atoms = [(r["symbol"], [float(r[a]) for a in ("x_pm", "y_pm", "z_pm")]) for r in rows("Q2", "ion-and-waters", "extract", "places.csv") if r["waters"] == "6" and r["shape"] == str(k)]
        x = 1.75 + 3.3 * (k - 1)
        cluster(c, atoms, *VIEWS[k], 0.47, (x, 3.2), hold=("Cl", "O"))
        lines(c, x, 0.9, "the lowest" if k == 1 else "+" + num(above[str(k)], 1) + " kJ/mol")
        lines(c, x, 0.45, f"shape {k}", color="muted", size="footnotesize")
