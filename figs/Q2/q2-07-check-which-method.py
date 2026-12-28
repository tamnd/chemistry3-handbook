"""Q2, Chapter 7, fig:cnf-check-method. Three curves of butane without names: MMFF94 without its term for the turn, the fitted curve, one cosine with three hills."""
from _q2_07 import EXACT, FULL, HYBRID, XTB, cos, data, figure, fitted, graph, np, page, radians, through, words


@figure("q2-07-check-which-method", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph of the energy of butane against the angle of its middle bond from 0 to 180 degrees, with three curves. Curve A falls from 14.8 at 0 degrees to about 2 at 75 degrees, has a low hill of 4.4 at 120 degrees and no deep valley at 60. Curve B starts at 16.6, has a valley of 2.9 near 60 degrees and a top of 15.2 at 120. Curve C starts at 13.7, is zero at 60 degrees, has a top of 13.7 at 120 and is zero at 180.")
def which(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.2, 1.15, 12.4, 6.45), (0, 180), (0, 18), range(0, 181, 30), range(0, 19, 3), "angle of the middle bond, degrees", "energy, kJ/mol")
    rows = [(int(r["held_deg"]), float(r["MMFF94_without_the_turn_kJ_mol"])) for r in data("butane-turn", "without-term") if r["held_deg"].isdigit()]
    zero = dict(rows)[180]
    xs = np.linspace(0, 180, 181)
    through(c, f, [(a, e - zero) for a, e in rows], color=HYBRID, width=1.8)
    through(c, f, [(x, fitted(x)) for x in xs], color=XTB, width=1.8)
    through(c, f, [(x, 13.71 / 2 * (1 - cos(3 * radians(x - 180)))) for x in xs], color=EXACT, width=1.8)
    words(c, *f(100, 4.3), "A", color=HYBRID)
    words(c, *f(120, 16.4), "B", color=XTB)
    words(c, *f(120, 12.4), "C", color=EXACT)
