"""O3, Chapter 12: check slope of bronsted."""

from _o3_12_draw import FULL, page, axes, computed, model, MODELS, np, tag, figure


@figure("o3-12-check-slope-of-bronsted", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two graphs of lg k against pKa with six points each. In A the points fall slowly, by about 0.3 for one unit. In "
            "B they fall by about 0.8, and one of the six lies far below the others.")
def check_slope_of_bronsted(c):
    page(c, FULL, 2.75)
    noise = np.array([0.05, -0.06, 0.02, 0.06, -0.05, -0.02])
    for j, (name, a, b, x) in enumerate((("A", 1.6, 0.3, [2, 3, 4, 5, 6, 7]), ("B", 3.8, 0.8, [2, 3, 3.6, 4.6, 6, 7]))):
        x0 = 1.3 + 6.6 * j
        at = axes(c, (x0, x0 + 4.9, 1.1, 5.7), (1, 8), (-3, 3), [2, 3, 4, 5, 6, 7], [-2, -1, 0, 1, 2], "p$K_\\mathrm{a}$", "$\\lg k_\\mathrm{HA}$")
        for u in (2, 3, 4, 5, 6, 7):
            c.segment(at(u, -3), at(u, 3), color="light", width=0.5, layer=0)
        for v in (-2, -1, 0, 1, 2):
            c.segment(at(1, v), at(8, v), color="light", width=0.5, layer=0)
        for k, u in enumerate(x):
            computed(c, *at(u, a - b * u + noise[k] - (1.7 if j == 1 and k == 2 else 0)), MODELS[name], 0.1)
        tag(c, name, x0 + 2.5, 6.25)
    model(c, 13.4, 0.25)
