"""O3, Chapter 12: problem ph curve."""

from _o3_12_draw import FULL, page, ACID, axes, curve, FREE, model, np, words, figure


@figure("o3-12-problem-ph-curve", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Logarithm of the rate constant against pH from 1 to 11 for two esters. Below pH 2 both lie on one falling line. "
            "The full curve turns up between pH 3 and 4 and is flat near minus 5 from pH 5 to 8. The dashed curve has its "
            "floor near minus 7. Both rise at the right.")
def problem_ph_curve(c):
    page(c, FULL, 2.95)
    at = axes(c, (1.6, 9.7, 1.1, 6.7), (1, 11), (-7.5, -2.5), list(range(1, 12)), [-7, -6, -5, -4, -3], "pH", "$\\lg\\,(k_\\mathrm{obs}$ in 1/s)")
    x = np.linspace(1, 11, 401)
    h = 10.0 ** -x
    for u in range(1, 12):
        c.segment(at(u, -7.5), at(u, -2.5), color="light", width=0.5, layer=0)
    for v in (-7, -6, -5, -4, -3):
        c.segment(at(1, v), at(11, v), color="light", width=0.5, layer=0)
    with_group = 1e-3 * h + 1e-5 * 1e-4 / (1e-4 + h) + 1.0 * 1e-14 / h
    without = 1e-3 * h + 1e-7 + 1.0 * 1e-14 / h
    curve(c, at, x, np.log10(with_group), (-7.5, -2.5), ACID, 2.0)
    curve(c, at, x, np.log10(without), (-7.5, -2.5), FREE, 1.8, "dashed")
    words(c, at(6.4, -4.72)[0], at(6.4, -4.72)[1], "with the group", ACID)
    words(c, at(5.5, -7.25)[0], at(5.5, -7.25)[1], "without it", FREE)
    model(c, 13.4, 0.4)
