"""Q2, Chapter 2, fig:lev-chains. The time of one energy with its slope for chains of carbon atoms. Data: data/Q2/small-field, times.csv."""
from _q2_02 import FORCE, FULL, HYBRID, INK, STRUT, computed, figure, frame, math, page, table, tens

METHODS = (("B3LYP/def2-SVP", HYBRID, ("B3LYP/def2-SVP",)), ("GFN2-xTB", "#0F6868", ("GFN2-xTB",)), ("MMFF94", FORCE, ("the force field", "MMFF94")))
X = (0, 2.5)


@figure("q2-02-time-for-growing-chains", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A graph with the number of carbon atoms of a chain from 1 to 256 to the right and the time upwards, both on scales with equal steps for equal factors. Three groups of points: a functional at the top from 7 to 166 seconds, "
            "a semiempirical method about a thousand times lower, and a force field about a thousand times lower again. A dashed line shows how steep the fourth power is. The points of the functional rise less steeply.")
def chains(c):
    page(c, FULL, 3.3)
    data = table("small-field", "times")
    f = frame(c, X, (-5, 4), (1.9, 1.2, 10.4, 7.6))
    f.axes("", "", grid=False, xticks=[], xticklabels=[], yticks=[], yticklabels=[])
    names = {4: "10 000", 2: "100", 0: "1", -2: "0.01", -4: "0.0001"}
    for k in names:
        c.segment(f(X[0], k), f(X[1], k), color="light", width=0.7)
    tens(c, "y", -5, 4, lambda k: f(0, k)[1], 1.9, labels=names)
    for n in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        x = f(math.log10(n), 0)[0]
        c.tick((x, 1.2), (0, 1))
        c.label((x, 1.2), str(n), pos="below", size="footnotesize", gap=2.6, math=False, tick=True)
    for name, colour, words in METHODS:
        at = [f(math.log10(int(r["carbon_atoms"])), math.log10(float(r["seconds_one_thread"]))) for r in data if r["method"] == name]
        c.path(at, color=colour, width=1.2)
        for p in at:
            computed(c, p, colour, r=2.4)
        for i, w in enumerate(words):
            c.text((at[-1][0] + 0.3, at[-1][1] - 0.42 * i), STRUT + w, pos="right", gap=0, color=colour)
    c.path([f(math.log10(n), math.log10(7.112) + 4 * math.log10(n)) for n in (1, 5.5)], color=INK, width=1.0, dash="dashed")
    c.text((f(math.log10(5.5), 0)[0] + 0.25, f(0, 3.72)[1]), STRUT + "so steep is the power 4", pos="right", gap=0)
    c.text((0.05, 7.95), STRUT + "time on one thread, s", pos="right", gap=0)
    c.text((6.1, 0.25), STRUT + "number of carbon atoms")
