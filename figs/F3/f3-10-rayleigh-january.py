"""F3, Chapter 10, fig:odd-rayleigh. Fourteen fillings of the globe of Rayleigh with nitrogen from the air."""

from _f3_10 import FAR, READ, farthest, limit, mean, near, rows, stdev

from chb.figlib import FULL, figure

AIR = [r for r in rows("F3", "rayleigh-1894", "extract", "weighings.csv") if r["from"] == "air"]
WAYS = (("hot copper", "no", "hot copper"), ("hot iron", "no", "hot iron"), ("ferrous hydrate", "no", "ferrous hydrate"),
        ("hot iron", "yes", "hot iron and discharge"))
GROUPS = [[float(r["mass_g"]) for r in AIR if r["way"] == way and r["electrified"] == el] for way, el, _ in WAYS]
ALL = [m for g in GROUPS for m in g]
assert [len(g) for g in GROUPS] == [5, 4, 3, 2] and len(AIR) == len(ALL) == 14 and max(ALL) == 2.31163
assert near(farthest(ALL), 3.10, 2) and near(limit(14), 2.51, 2) and near(limit(14, 0.01), 2.76, 2)
assert sorted(ALL)[-1] - sorted(ALL)[-2] > 0.001 and near(stdev([m for g in GROUPS[:3] for m in g]), 0.00014, 5) and near(mean(ALL), 2.31023, 5)


@figure("f3-10-rayleigh-january", size=(FULL, 2.6), kind="graph",
        alt="Four groups of dots side by side, the mass above 2.3100 grams in milligrams. Hot copper: five dots between 0.12 and 0.35. Hot iron: "
            "four between minus 0.14 and 0.17. Ferrous hydrate: three between 0.10 and 0.28. Hot iron with electric discharge: one at 1.63, "
            "marked with an arrow as 1 January, and one at minus 0.44, 4 January.")
def rayleigh_january(c):
    def y(m):
        return 1.9 * 1000 * (m - 2.3100)
    c.segment((0, 0), (12.6, 0), color="#D8D8D8", width=0.6)
    c.segment((0, -1.1), (0, 3.6), width=0.6)
    for t in (-0.5, 0.0, 0.5, 1.0, 1.5):
        c.tick((0, 1.9 * t), direction=(1, 0))
        c.label((0, 1.9 * t), f"${t:.1f}$", pos="left", size="footnotesize", tick=True, gap=4)
    c.text((-0.6, 3.95), "mass above 2.3100 g, in mg", pos="right", gap=0)
    for j, (g, (_, el, words)) in enumerate(zip(GROUPS, WAYS, strict=True)):
        x0 = 0.55 + 3.1 * j
        for k, m in enumerate(g):
            c.point((x0 + 0.42 * k, y(m)), color=FAR if m == max(ALL) else READ, hollow=el == "yes", r=2.8)
        c.text((x0 + 0.21 * (len(g) - 1), -1.45), words, pos="center", color="ink", gap=0)
    x1 = 0.55 + 3.1 * 3
    c.arrow((x1 - 1.3, y(2.31163)), (x1 - 0.15, y(2.31163)), color=FAR, width=1.0)
    c.text((x1 - 1.3, y(2.31163)), "1 January", pos="left", color=FAR, gap=3)
    c.text((x1 + 0.42, y(2.30956)), "4 January", pos="right", color=READ, gap=5)
