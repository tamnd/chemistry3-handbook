"""Q2, Chapter 9, fig:spr-square. The error of the total energy against the time step, by two rules."""

from _q2_09 import FIELD, FULL, GREY, SMALL, WARN, argon, computed, graph, line_fit, log10, page, words

from chb.figlib import figure


@figure("q2-09-error-falls-as-the-square", size=(FULL, 2.9), kind="graph",
        alt="Both axes in powers of ten: the error of the total energy for each ball against the step in femtoseconds. The points of the simple "
            "rule climb with slope one, from 0.05 to 6 kilojoules per mole. The points of the better rule climb with slope two, from two "
            "millionths at 1.25 femtoseconds to three thousandths at 40.")
def fig(c):
    page(c, FULL, 2.9)
    s = argon("steps")
    good = [(log10(r["step_fs"]), log10(r["spread_of_total_kJ_mol"])) for r in s if r["rule"] == "better" and r["step_fs"] <= 40]
    poor = [(log10(r["step_fs"]), log10(r["total_end_minus_start_kJ_mol"])) for r in s if r["rule"] == "simple"]
    k, k2 = line_fit(good), line_fit(poor[:5])
    assert (round(k[0], 1), round(k2[0], 1)) == (2.0, 1.2) or (round(k[0], 1), round(k2[0], 1)) == (2.0, 1.1), (k, k2)
    f = graph(c, (1.7, 1.5, 9.6, 6.2), (-0.6, 1.8), (-6, 1), (), (), "time step / fs", "error of the total energy / (kJ/mol for each ball)")
    for x, a in ((0, "1"), (1, "10")):
        words(c, f(x, 0)[0], 1.22, a, size=SMALL)
        c.segment(f(x, -6), f(x, 1), color=GREY, width=0.4)
    for y in (-6, -4, -2, 0):
        words(c, 1.55, f(0, y)[1], f"$10^{{{y}}}$" if y else "1", pos="left", size=SMALL)
        c.segment(f(-0.6, y), f(1.8, y), color=GREY, width=0.4)
    for (m, b), hue, x in ((k, FIELD, (0, 1.7)), (k2, WARN, (-0.55, 1.1))):
        c.segment(f(x[0], m * x[0] + b), f(x[1], m * x[1] + b), color=hue, width=1.2)
    computed(c, [f(*p) for p in good])
    computed(c, [f(*p) for p in poor], color=WARN)
    words(c, 9.9, 5.4, "the simple rule: slope 1", pos="right", color=WARN)
    words(c, 9.9, 3.4, "the better rule: slope 2", pos="right", color=FIELD)
