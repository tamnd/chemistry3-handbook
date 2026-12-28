"""Q2, Chapter 3, fig:bas-add-rung, the still picture: how far four numbers move at each step. Data: data/Q2/water-ladder, data/Q2/set-trials."""
from _q2_03 import DUNNING, FORCE, FULL, HF, HYBRID, STRUT, WAVE, bar, figure, ladder, lines, math, page, table, tens
from _q2_03_rungs import rungs

STEPS = ("D to T", "T to Q", "Q to 5")


@figure("q2-03-add-one-rung", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Four groups of bars on a scale with equal steps for equal factors: the HF energy, the part that MP2 adds, the dipole moment and the polarizability. Each group has a bar for the step from D to T, from T to Q and from Q to 5. "
            "The bars of the HF energy are by far the shortest.")
def rung(c):
    page(c, FULL, 3.0)
    l, r, pulled = ladder(), rungs(), {x["set"]: float(x["polarizability_A3"]) for x in table("set-trials", "pulled")}
    groups = (("HF energy", [l[b][1] for b in DUNNING], HF), ("what MP2 adds", [r[k] for k in (2, 3, 4, 5)], WAVE),
              ("dipole moment", [l[b][2] for b in DUNNING], HYBRID), ("polarizability", [pulled[b] for b in DUNNING if b in pulled], FORCE))
    moved = [[100 * abs((v[i + 1] - v[i]) / v[i + 1]) for i in range(len(v) - 1)] for _, v, _ in groups]
    low = math.floor(math.log10(min(map(min, moved))))
    high = math.ceil(math.log10(max(map(max, moved))))

    def x(k):
        return 4.6 + 8.4 * (k - low) / (high - low)

    for k in range(low, high + 1):
        c.segment((x(k), 1.2), (x(k), 7.3), color="light", width=0.7)
    tens(c, "x", low, high, x, 1.2)
    for j, ((name, _, colour), m) in enumerate(zip(groups, moved, strict=True)):
        y = 6.9 - 1.5 * j
        lines(c, 0.05, y - 0.4, name, pos="right", color=colour)
        for i, step in enumerate(STEPS):
            c.text((4.5, y - 0.4 * i), STRUT + step, pos="left", gap=0, size="small", color="muted")
            if i < len(m):
                bar(c, x(low), y - 0.4 * i - 0.15, x(math.log10(m[i])), y - 0.4 * i + 0.15, colour, k=0.4 + 0.2 * i)
            else:
                c.text((x(low), y - 0.4 * i), STRUT + "not computed here", pos="right", gap=4, size="small", color="muted")
    c.text((8.8, 0.25), STRUT + "how far the number moved, percent")
