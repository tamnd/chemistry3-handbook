"""Q2, Chapter 4, fig:min-stiff-soft. The energy of ethanol for a stretch, a bend and a twist of the O-H group, against the way of the hydrogen atom."""
from _q2_04 import BAD, FULL, HYBRID, SLOPE, STRUT, computed, figure, frame, lines, np, num, page, rows


@figure("q2-04-stiff-and-soft", size=(FULL, 3.0), kind="graph",
        alt="A graph of the energy against the way of the hydrogen atom, from 20 pm on one side to 20 pm on the other. The stretch is a steep and narrow valley, the bend is a wide one, and the twist is nearly a flat line.")
def chart(c):
    page(c, FULL, 3.0)
    data = {}
    for r in rows("Q2", "walks", "extract", "stiff-and-soft.csv"):
        data.setdefault(r["kind"], []).append((float(r["path_pm"]), float(r["energy_kJ_per_mol"])))
    f = frame(c, (-21, 21), (-3, 125), (1.6, 1.2, 12.9, 7.0))
    f.axes("", "", xticks=(-20, -10, 0, 10, 20), yticks=(0, 40, 80, 120), grid=True, over=0)
    lines(c, 7.25, 0.42, "way of the hydrogen atom, pm")
    c.text((1.75, 7.25), STRUT + "energy above the best shape, kJ/mol", pos="right", gap=0)
    at = {(k, x): e for k, p in data.items() for x, e in p}
    assert [round(at[k, 12]) for k in ("stretch", "bend")] == [35, 6] and round(at["stretch", -12]) == 55 and round(at["twist", 12], 1) == 0.3
    for kind, color in (("stretch", BAD), ("bend", SLOPE), ("twist", HYBRID)):
        p = data[kind]
        x, y = np.array(p).T
        fit, s = np.polyfit(x, y, 6), np.linspace(-20, 20, 200)
        c.path([f(a, b) for a, b in zip(s, np.polyval(fit, s), strict=True) if b < 124], color=color, width=1.8)
        for q in p:
            if q[1] < 124:
                computed(c, f(*q), color)
    for q, words, color in (((-15.2, 108), "stretch", BAD), ((-18.5, 24), "bend", SLOPE), ((-19.7, 6.5), "twist", HYBRID)):
        c.text(f(*q), STRUT + words, pos="right", gap=0, color=color)
