"""Q2, Chapter 7, fig:cnf-slides. The energy of alanine against the turn of the bond between the middle carbon and the acid group. Data: data/Q2/alanine-shapes, turn.csv, GFN2-xTB."""
from _q2_07 import EXACT, FULL, HARTREE, INK, XTB, arrow, computed, data, figure, graph, lines, page, through


@figure("q2-07-third-shape-slides-away", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="A graph with the angle of the bond to the acid group from minus 180 to 180 degrees to the right and the energy from 0 to 10 kJ/mol upwards. The deep valley of shape I lies near minus 15 degrees. At both ends lies a second valley at 4.9 kJ/mol. The pass on the left is 6.9 high and the one on the right 7.8. An arrow goes from the second valley over the left pass down to shape I.")
def slide(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.0, 1.15, 12.6, 6.7), (-180, 180), (0, 10), range(-180, 181, 60), range(0, 11, 2), "angle of the bond to the acid group, degrees", "energy, kJ/mol")
    best = {}
    for r in data("alanine-shapes", "turn"):
        if r["turn_O_deg"] == "0":
            a, e = int(r["turn_C_deg"]), HARTREE * float(r["GFN2_Eh"])
            a = (a + 180) % 360 - 180
            best[a] = min(best.get(a, 1e9), e)
    low = min(best.values())
    curve = sorted((a, e - low) for a, e in best.items())
    curve.append((180, curve[0][1]))
    d = dict(curve)
    assert len(curve) == 25 and (round(d[-135], 1), round(d[165], 1), round(d[75], 1)) == (6.9, 4.9, 7.8)
    through(c, f, curve, color=XTB, width=1.6)
    computed(c, [f(a, e) for a, e in curve], color=XTB)
    lines(c, *f(-15, 1.6), "shape I", color=INK)
    lines(c, *f(168, 3.9), "shape 3", pos="left", gap=0, color=INK)
    lines(c, *f(-176, 3.9), "shape 3", pos="right", gap=0, color=INK)
    pts = [f(a, d[a] + 0.95) for a in (-165, -150, -135, -120, -105, -90, -75, -60, -45)]
    c.path(pts, color=EXACT, width=1.6)
    arrow(c, pts[-2], pts[-1], color=EXACT, width=1.6)
    lines(c, *f(-105, 8.9), "over a pass of 2.0", color=EXACT)
