"""Q2, Chapter 11, fig:chg-gap. The gap of the levels and the first excited state of three molecules."""

from _q2_11 import FULL, GRADIENT, HF, HYBRID, SMALL, graph, levels, measured, our, page, rect, steps, words

from chb.figlib import figure


@figure("q2-11-gap-is-no-colour", size=(FULL, 2.7), kind="graph",
        alt="Three groups of bars for water, ethene and formaldehyde. In each group the gap by Hartree-Fock is the longest bar, the gap by B3LYP is shorter, and the first excited state is "
            "again another height. For ethene a filled dot shows the measured band at 7.25 electronvolt.")
def fig(c):
    page(c, FULL, 2.7)
    three = ("water", "ethene", "formaldehyde")
    first = {s: min(float(r["energy_eV"]) for r in our("absorption") if r["structure"] == s) for s in three}
    gap = {(s, m): levels(s, m)[1] - levels(s, m)[0] for s in three for m in ("HF", "B3LYP")}
    top = steps(0, max(gap.values()), 5)[-1]
    f = graph(c, (1.3, 1.05, 9.3, 5.8), (0, 3), (0, top), [], range(0, int(top) + 1, 5), "", "energy, eV")
    for i, s in enumerate(three):
        for k, (v, color) in enumerate(((gap[s, "HF"], HF), (gap[s, "B3LYP"], HYBRID), (first[s], GRADIENT))):
            a, b = f(i + 0.14 + 0.24 * k, 0), f(i + 0.35 + 0.24 * k, v)
            rect(c, *a, *b, color=color, fill=color, k=0.7, width=0.9)
            words(c, (a[0] + b[0]) / 2, b[1] + 0.22, f"{v:.1f}", size=SMALL)
        words(c, f(i + 0.49, 0)[0], 0.6, s)
    measured(c, [f(1 + 0.14 + 0.48 + 0.105, 7.25)])
    for i, (s, color) in enumerate((("gap, Hartree-Fock", HF), ("gap, B3LYP", HYBRID), ("first excited state", GRADIENT))):
        rect(c, 9.7, 4.95 - 0.7 * i, 10.0, 5.25 - 0.7 * i, color=color, fill=color, k=0.7, width=0.9)
        words(c, 10.15, 5.1 - 0.7 * i, s, pos="right", gap=0)
    measured(c, [(9.85, 3.0)])
    words(c, 10.15, 3.0, "measured", pos="right", gap=0)
