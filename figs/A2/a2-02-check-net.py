"""A2, Chapter 2, fig:mas-check-net. Two nets with ions of the whole numbers 28 and 43 for the question."""

from _a2_02 import FULL, GREY, MASS, STRUT, exact, figure, page, tex

ROWS = ((28.0064, 40, 27.990, 28.035, ("CO", "N2", "CH2N", "C2H4"), (27.99, 28.0, 28.01, 28.02, 28.03)),
        (43.0400, 300, 43.000, 43.060, ("CHNO", "C2H3O", "CH3N2", "C2H5N", "C3H7"), (43.0, 43.01, 43.02, 43.03, 43.04, 43.05, 43.06)))


@figure("a2-02-check-net", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two axes. On the first one, from 27.99 to 28.035, a narrow net stands at 28.0064, and lines stand at CO 27.9944, N2 "
            "28.0056, CH2N 28.0182 and C2H4 28.0308. On the second one, from 43.00 to 43.06, a wide net stands at 43.0400, and "
            "lines stand at CHNO 43.0053, C2H3O 43.0178, CH3N2 43.0291, C2H5N 43.0416 and C3H7 43.0542.")
def check_net(c):
    page(c, FULL, 3.0)
    for k, (at, ppm, lo, hi, ions, ticks) in enumerate(ROWS):
        y, x0, x1 = 5.0 - 3.75 * k, 0.6, 12.9
        x = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
        d = at * ppm * 1e-6
        c.polygon([(x(at - d), y), (x(at + d), y), (x(at + d), y + 1.6), (x(at - d), y + 1.6)], color=GREY, width=0.8, fill="#E7ECEF")
        c.segment((x0, y), (x1, y), color="ink", width=0.8)
        c.segment((x(at), y), (x(at), y + 1.6), color=MASS, width=1.0, dash="dashed")
        c.text((x(at), y + 1.92), STRUT + f"{at:.4f}, {ppm} ppm", color=MASS)
        for f in ions:
            m = exact(f, True)
            c.segment((x(m), y), (x(m), y + 0.85), color="ink", width=1.8)
            c.text((x(m) + {"N2": -0.42, "C2H5N": 0.5, "CH3N2": 0.42, "C3H7": 0.4}.get(f, 0), y + 1.15), STRUT + ("HNCO" if f == "CHNO" else tex(f)))
        for t in ticks:
            c.tick((x(t), y), (0, 1), length=5)
            c.text((x(t), y - 0.36), STRUT + f"{t:.2f}", color="mutedtext")
    c.text((6.75, 0.35), STRUT + "mass of the ion in u")
