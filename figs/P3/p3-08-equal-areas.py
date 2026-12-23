"""P3, Chapter 8, fig:fug-equal-areas. The level that cuts off two equal areas, at 0.9 of the critical temperature. The moving figure is
interactive/equal-areas."""

from _p3_08 import HEAT, WORK, P, area, dot, line, page, physics, tint, waals, words

from chb.figlib import FULL, figure

T = 0.9


@figure("p3-08-equal-areas", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A line with a loop at 0.9 of the critical temperature and a level at 0.647 of the critical pressure. The level cuts the line at 0.603, 1.091 and 2.349 critical volumes. "
            "The blue area under the level and the red one above it are both 0.0618.")
def areas(c):
    page(c, FULL, 3.2)
    p, vl, vm, vg = waals(T)
    low, high = -area(vl, vm, T, p), area(vm, vg, T, p)
    assert (round(p, 3), round(low, 4), round(high, 4)) == (0.647, 0.0618, 0.0618) and [round(v, 3) for v in (vl, vm, vg)] == [0.603, 1.091, 2.349]
    f = physics.Frame(c, (0.4, 3.2), (0.35, 1.0), box=(1.1, 1.1, 11.4, 7.3))
    f.axes("", "", "", "", xticks=(0.5, 1, 1.5, 2, 2.5, 3), yticks=(0.4, 0.6, 0.8, 1.0), yticklabels=["0.4", "0.6", "0.8", "1.0"])
    for v0, v1, col in ((vl, vm, WORK), (vm, vg, HEAT)):
        c.path([tuple(f(v, P(v, T))) for v in (v0 + (v1 - v0) * k / 90 for k in range(91))], closed=True, fill=tint(col, 0.65), color=None)
    line(c, f, [(v, P(v, T)) for v in (0.45 + 2.75 * k / 3000 for k in range(3001))], "ink", 1.8)
    c.segment(tuple(f(0.4, p)), tuple(f(3.2, p)), color="ink", width=1.0, dash="dashed")
    for v, name, dx in ((vl, r"$V_\mathrm{l}$", -0.3), (vm, "", 0), (vg, r"$V_\mathrm{g}$", 0.1)):
        dot(c, f(v, p), "ink", 0.08)
        if name:
            words(c, f(v, 0)[0] + dx, f(0, p)[1] + (-0.36 if dx < 0 else 0.36), name)
    words(c, *f(0.79, 0.555), "$0.0618$", WORK)
    words(c, *f(1.6, 0.68), "$0.0618$", HEAT)
    words(c, 11.5, f(0, p)[1], "$0.647$", pos="right")
    words(c, 0.1, 7.7, r"$p/p_\mathrm{c}$", "mutedtext", pos="right")
    words(c, 6.2, 0.35, r"$V_\mathrm{m}/V_\mathrm{c}$")
