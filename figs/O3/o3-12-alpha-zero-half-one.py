"""O3, Chapter 12: alpha zero half one."""

from _o3_12_draw import FULL, page, ACID, axes, computed, GREY, model, words, figure


@figure("o3-12-alpha-zero-half-one", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Three graphs of lg k against pKa with slopes 0, one half and one. Under them stands the factor for an acid a "
            "hundred times as strong: 1, 10 and 100.")
def alpha_zero_half_one(c):
    page(c, FULL, 2.65)
    for j, (al, name, f) in enumerate(((0.0, "0", "1"), (0.5, "0.5", "10"), (1.0, "1", "100"))):
        x0 = 1.0 + 4.4 * j
        at = axes(c, (x0, x0 + 3.5, 1.95, 5.6), (0, 8), (-5, 5), [1, 3, 5, 7], [-4, 0, 4], "p$K_\\mathrm{a}$", "", ywords=None if j == 0 else [""] * 3)
        c.path([at(0.5, 3.5 * al), at(7.5, -3.5 * al)], color=ACID, width=1.8)
        p, q = at(5, -al), at(3, al)
        if al:
            c.path([p, (q[0], p[1]), q], color=GREY, width=0.8, dash="dashed")
        for s in (p, q):
            computed(c, *s, ACID, 0.09)
        words(c, x0 + 1.8, 6.2, "$\\alpha$ = " + name)
        words(c, x0 + 1.75, 0.65, f"100 × as strong: {f} × as fast", ACID)
    words(c, 0.2, 6.0, "$\\lg k_\\mathrm{HA}$", pos="right")
    model(c, 13.4, 0.2)
