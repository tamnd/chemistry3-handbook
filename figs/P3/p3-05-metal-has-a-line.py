"""P3, Chapter 5, fig:low-metal. The heat capacity of copper between 1 and 6 K, divided by T, against T squared."""

from _p3_05 import GREY, HEAT, MATTER, dot, draw, note, page, physics, tint, top, under, words

from chb.figlib import FULL, figure

COPPER = {1: 0.743, 2: 1.77, 3: 3.37, 4: 5.82, 5: 9.43, 6: 14.5}  # mJ/(mol K), from nsrds1968


@figure("p3-05-metal-has-a-line", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Heat capacity of copper over T against T squared. Six points from 1 to 6 K lie on a line that meets the left side at 0.70. A dashed line for the lattice alone starts at zero and runs "
            "at the same distance below.")
def metal(c):
    page(c, FULL, 3.0)
    y1, y2 = COPPER[1], COPPER[2] / 2
    a = (y2 - y1) / 3
    g = y1 - a
    assert (round(g, 2), round(1000 * a, 0)) == (0.70, 47), (g, a)
    f = physics.Frame(c, (0, 38), (0, 2.75), box=(1.1, 1.75, 13.0, 6.7))
    c.path([tuple(f(*p)) for p in ((0, 0), (36, 36 * a), (36, g + 36 * a), (0, g))], closed=True, fill=tint(MATTER, 0.85), color=None)
    f.axes("", "", "", "", xticks=[T * T for T in COPPER], xticklabels=[""] * 6, yticks=(0, 0.5, 1, 1.5, 2, 2.5))
    draw(c, f, [(0, 0), (36, 36 * a)], GREY, 1.3, "dashed")
    draw(c, f, [(0, g), (36, g + 36 * a)], HEAT, 1.6)
    for T, cp in COPPER.items():
        assert abs(cp / T - (g + a * T * T)) < 0.05, (T, cp / T, g + a * T * T)
        dot(c, f(T * T, cp / T), HEAT, 0.09)
        words(c, f(T * T, 0)[0], 1.4, f"{T} K", size="footnotesize")
        words(c, f(T * T, 0)[0], 0.95, f"{T * T}", "mutedtext", size="footnotesize")
    note(c, tuple(f(0, g)), tuple(f(1.6, 1.75)), r"$\gamma = 0.70$")
    words(c, *f(20, 1.28), "the share of the electrons", MATTER)
    words(c, *f(28, 0.62), "lattice only", "mutedtext")
    words(c, 7.1, 0.35, r"$T^2$ \strut in K$^2$", "mutedtext")
    top(c, 7.25, r"$C_{p,\mathrm{m}}/T$ \strut in mJ/(mol K$^2$)")
