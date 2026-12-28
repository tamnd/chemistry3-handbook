"""Q2, Chapter 8, fig:sur-three-waters-around. The lowest shapes of a chloride ion with one, three and six water molecules, from data/Q2/ion-and-waters."""
from _q2_08 import FULL, INK, cluster, figure, lines, math, num, page, rows

VIEWS = {1: (0, 10), 3: (20, 25), 6: (20, 20)}


@figure("q2-08-three-waters-around", size=(FULL, 2.6), kind="molecule-3d", alt="TODO")
def chart(c):
    page(c, FULL, 2.6)
    for n, x in ((1, 2.0), (3, 6.4), (6, 11.2)):
        atoms = [(r["symbol"], [float(r[k]) for k in ("x_pm", "y_pm", "z_pm")]) for r in rows("Q2", "ion-and-waters", "extract", "places.csv") if r["waters"] == str(n) and r["shape"] == "1"]
        cluster(c, atoms, *VIEWS[n], 0.68, (x, 3.85), hold=("Cl", "O"))
        ion, h, o = atoms[0][1], [p for s, p in atoms if s == "H"], [p for s, p in atoms if s == "O"]
        d = sorted(math.dist(ion, p) for p in h)
        w = sorted(math.dist(a, b) for a in h for b in o if 130 < math.dist(a, b) < 230)
        print(n, "Cl to H", [round(v) for v in d if v < 300], "O-H to O", [round(v) for v in w])
        lines(c, x, 0.85, f"{n} water molecule" + ("s" if n > 1 else ""))
        lines(c, x, 0.4, f"nearest H at {num(d[0], 0)} pm", color="muted", size="footnotesize")
    c.path([(0.2, 6.3), (0.2, 6.15), (0.2 + 1.36, 6.15), (0.2 + 1.36, 6.3)], color=INK, width=1.0)
    lines(c, 1.7, 6.2, "200 pm", size="footnotesize", pos="right")
