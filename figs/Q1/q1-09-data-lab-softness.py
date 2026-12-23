"""Q1, Chapter 9, fig:nud-lab-plot. Polarizability against ionization energy on logarithmic scales. Data: data/Q1/soft-atoms."""

from _q1_09 import FULL, INK, KINETIC, PLUS, SQUARE, frame, math, np, page, read, text

from chb.figlib import figure

H = 3.3
ROWS = [(r["atom"], float(r["ionization_energy_eV"]), float(r["polarizability_A3"])) for r in read("atoms")]
HYD = next((e, a) for n, e, a in ROWS if n == "H")
slope = float(np.polyfit([math.log(e) for _, e, _ in ROWS], [math.log(a) for _, _, a in ROWS], 1)[0])
assert len(ROWS) == 10 and round(slope, 2) == -2.94
PLACE = {"H": "below left", "He": "above right", "Li": "above right", "Na": "left", "K": "above right"}


@figure("q1-09-data-lab-softness", size=(FULL, H), kind="graph",
        alt="Ten points on two logarithmic scales, polarizability from 0.1 to 100 cubic angstrom against ionization energy from 4 to 30 eV. The points fall from potassium at the upper left to helium at the lower right. A dashed line with the slope -2 and a full line with the slope -3 go through hydrogen. The alkali metals lie near the steeper line, argon, krypton and xenon above both.")
def lab(c):
    page(c, FULL, H)
    g = math.log10
    f = frame(c, (g(4), g(30)), (-1, 2), (1.7, 1.2, 11.7, 7.3))
    f.axes(r"E_\mathrm{i}", r"\alpha'", "eV", "Å^3", xticks=[g(v) for v in (4, 5, 7, 10, 15, 20, 30)], xticklabels=["4", "5", "7", "10", "15", "20", "30"], yticks=[-1, 0, 1, 2], yticklabels=["0.1", "1", "10", "100"], over=0.2)
    for s, col, dash, pos in ((-2, PLUS, "dashed", "below left"), (-3, KINETIC, "solid", "above right")):
        h = lambda e, s=s: HYD[1] * (e / HYD[0]) ** s
        ends = [e for e in np.geomspace(4, 30, 400) if 0.1 <= h(e) <= 100]
        c.path([f(g(ends[0]), g(h(ends[0]))), f(g(ends[-1]), g(h(ends[-1])))], color=col, width=1.4, dash=dash)
        e = 7.2 if s == -2 else 5.9
        text(c, *f(g(e), g(h(e))), f"slope $-{-s}$", col, pos, gap=4)
    for n, e, a in ROWS:
        c.point(f(g(e), g(a)), color=SQUARE if n != "H" else INK, r=3.2)
        text(c, *f(g(e), g(a)), n, INK, PLACE.get(n, "above right"), gap=3)
