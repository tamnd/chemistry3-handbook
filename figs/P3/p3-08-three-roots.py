"""P3, Chapter 8, fig:fug-roots. One pressure cuts a cold line three times and a hot line once (van der Waals, critical units)."""

from _p3_08 import HEAT, WORK, P, cuts, dot, line, page, physics, words

from chb.figlib import FULL, figure

LEVEL, COLD, HOT = 0.60, 0.88, 1.15


@figure("p3-08-three-roots", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two lines of van der Waals and a level at 0.60 of the critical pressure. The cold line, at 0.88 of the critical temperature, is cut at 0.58, 1.14 and 2.53 critical "
            "volumes. The hot line, at 1.15, is cut only once, at 4.39.")
def roots(c):
    page(c, FULL, 3.0)
    f = physics.Frame(c, (0, 5.5), (0, 2), box=(1.1, 1.1, 11.0, 6.9))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 0.5, 1, 1.5, 2))
    vs = [0.36 + 5.14 * (k / 600) ** 1.6 for k in range(601)]
    for t, col, y in ((COLD, WORK, 0.33), (HOT, HEAT, 0.56)):
        line(c, f, [(v, P(v, t)) for v in vs], col, 1.8)
        words(c, 11.15, f(0, P(5.5, t))[1] + (0.12 if t > 1 else -0.05), f"${t:g}$" + r" $T_\mathrm{c}$", col, pos="right")
    c.segment(tuple(f(0, LEVEL)), tuple(f(5.5, LEVEL)), color="ink", width=1.0, dash="dashed")
    a, b = cuts(LEVEL, COLD), cuts(LEVEL, HOT)
    assert len(a) == 3 and len(b) == 1 and [round(v, 2) for v in a + b] == [0.58, 1.14, 2.53, 4.39]
    for v, col in [(v, WORK) for v in a] + [(b[0], HEAT)]:
        q = f(v, LEVEL)
        dot(c, q, col, 0.1)
    for v, name in zip(a, ("$1$", "$2$", "$3$"), strict=True):
        words(c, f(v, 0)[0] + 0.24, f(0, LEVEL)[1] + 0.33, name, WORK)
    words(c, f(b[0], 0)[0] + 0.1, f(0, LEVEL)[1] + 0.38, "only one", HEAT)
    words(c, 0.1, 7.3, r"$p/p_\mathrm{c}$", "mutedtext", pos="right")
    words(c, 6.0, 0.35, r"$V_\mathrm{m}/V_\mathrm{c}$")
