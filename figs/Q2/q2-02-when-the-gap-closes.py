"""Q2, Chapter 2, fig:lev-gap. The energy of H2 against the distance, by three methods. Data: data/Q2/small-pairs, hydrogen.csv."""
from _q2_02 import FULL, HF, INK, STRUT, WAVE, computed, figure, frame, lines, page, table


@figure("q2-02-when-the-gap-closes", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with the distance of two hydrogen nuclei from 50 to 600 picometres to the right and the energy upwards. All three curves have a valley near 74 picometres. Far out, the exact curve goes to zero, "
            "the curve of HF stays far above zero, and the curve of MP2 bends down again.")
def hydrogen(c):
    page(c, FULL, 3.0)
    data = [r for r in table("small-pairs", "hydrogen")]
    f = frame(c, (40, 610), (-500, 1000), (1.7, 1.1, 10.3, 7.1))
    f.axes("", "", grid=True, xticks=[100, 200, 300, 400, 500, 600], xticklabels=["100", "200", "300", "400", "500", "600"], yticks=[-500, 0, 500, 1000], yticklabels=["−500", "0", "500", "1000"])
    c.segment(f(40, 0), f(610, 0), color="muted", width=0.9)
    for key, colour in (("HF_kJ_mol", HF), ("MP2_kJ_mol", WAVE), ("all_kJ_mol", INK)):
        at = [f(float(r["distance_pm"]), float(r[key])) for r in data if -500 < float(r[key]) < 1000]
        c.path(at, color=colour, width=1.3)
        for p in at:
            computed(c, p, colour, r=1.7)
    c.text((0.05, 7.4), STRUT + "energy, kJ/mol", pos="right", gap=0)
    c.text((6.0, 0.25), STRUT + "distance of the nuclei, pm")
    last = data[-1]
    for key, colour, words in (("HF_kJ_mol", HF, ("HF",)), ("MP2_kJ_mol", WAVE, ("MP2",)), ("all_kJ_mol", INK, ("all", "determinants"))):
        lines(c, 10.55, f(600, float(last[key]))[1], *words, pos="right", color=colour)
