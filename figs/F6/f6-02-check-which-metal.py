"""F6, Chapter 2, fig:alc-check-metal. Four pieces that are sold as gold with silver. Invented; the curve is computed."""

from _f6_02 import FULL, INK, SOURCE, alloy, curve, figure, page, plane, say

POINTS = (("A", 90, 17.8), ("B", 75, 14.0), ("C", 60, 17.0), ("D", 100, 19.3))


@figure("f6-02-check-which-metal", size=(FULL * 0.9, 2.75), aspect="auto", kind="graph",
        alt="The curve of the density of gold with silver against the share of gold, and four points. A at 90 percent and 17.8 lies on the curve. B at 75 percent and 14.0 lies below it. "
            "C at 60 percent and 17.0 lies above it. D at 100 percent and 19.3 lies at its end.")
def which(c):
    page(c, FULL * 0.9, 2.75)
    at = plane(c, (1.1, 1.25, 8.9, 6.25), (0, 100), (10, 20), (0, 25, 50, 75, 100), (10, 12, 14, 16, 18, 20), "gold that the seller claims, percent of the mass",
               "density that was measured, in g/cm³")
    curve(c, [at(100 * k / 50, alloy(k / 50, "Ag")) for k in range(51)], "#64748B", 2.0)
    side = {"A": (0.3, -0.25), "B": (0.3, -0.05), "C": (-0.3, 0.05), "D": (0.35, 0.0)}
    gap = {n: v - alloy(w / 100, "Ag") for n, w, v in POINTS}
    assert abs(gap["A"]) < 0.05 and gap["B"] < -1.5 and gap["C"] > 2 and abs(gap["D"]) < 0.01
    for name, w, v in POINTS:
        x, y = at(w, v)
        c.circle((x, y), 0.11, color=SOURCE, fill=SOURCE, width=0.5)
        say(c, x + side[name][0], y + side[name][1], r"\textbf{" + name + "}", color=INK, size="small")
    say(c, 9.6, 3.4, ["the curve:", "gold with", "silver"], pos="right", color="#475569")
