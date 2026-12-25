"""M1, Chapter 7: three energies make one."""

from _m1_07 import GREY, ONE, RADICAL, THREE, graph, page, tint, words

from chb.figlib import FULL, figure


H = 2.4


@figure("m1-07-three-energies-make-one", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two rows of bars that go up and down one after the other. For the speed: plus 32.5, plus 68.0, minus 12.5 gives 88.0. For the length: plus 32.5, "
            "minus 68.0, minus 12.5 gives minus 48.0.")
def energies(c):
    page(c, FULL, H)
    for x0, title, sign, total in ((1.35, "speed", 1, 88.0), (8.0, "length", -1, -48.0)):
        f = graph(c, (0, 4), (-55, 110), (x0, 0.95, x0 + 5.3, 5.2), (), (-50, 0, 50, 100), "", title + ", in kJ/mol")
        c.path([f(0, 0), f(4, 0)], color="ink", width=1.0)
        level = 0
        for k, (v, ink, name) in enumerate(((32.5, ONE, "growth"), (sign * 68.0, RADICAL, "half birth"), (-12.5, THREE, "half end"), (total, GREY, "sum"))):
            start = 0 if k == 3 else level
            a, b = f(k + 0.17, start), f(k + 0.83, start + v)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(ink, 0.35 if k < 3 else 0.15), color=ink, width=1.1)
            top = max(a[1], b[1]) if v > 0 else min(a[1], b[1])
            words(c, (a[0] + b[0]) / 2, top + (0.24 if v > 0 else -0.24), (f"+{v:.1f}" if v > 0 else rf"$-${-v:.1f}") if k < 3 else (f"{v:.1f}" if v > 0 else rf"$-${-v:.1f}"))
            words(c, (a[0] + b[0]) / 2, 0.5, name, "mutedtext")
            if k < 3:
                level += v
        assert abs(level - total) < 1e-9
