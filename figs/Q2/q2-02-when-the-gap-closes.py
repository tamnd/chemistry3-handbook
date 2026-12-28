"""Q2, Chapter 2, fig:lev-gap. The energy of H2 against the distance, by three methods. Data: data/Q2/few-lifts, hydrogen.csv."""
from _q2_02 import FULL, HF, INK, KJ, STRUT, WAVE, computed, figure, frame, lines, page, table

BOHR, TWO = 52.9177, -0.933164          # pm; the energy of two hydrogen atoms far apart in this set


@figure("q2-02-when-the-gap-closes", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with the distance of two hydrogen nuclei from 50 to 530 picometres to the right and the energy upwards. All three curves have a valley near 74 picometres. Far out, the curve with all determinants goes to zero, "
            "the curve of HF climbs far above zero, and the curve of MP2 turns round and falls deeper than the valley.")
def hydrogen(c):
    page(c, FULL, 3.0)
    data = table("few-lifts", "hydrogen")
    f = frame(c, (40, 540), (-650, 1000), (1.7, 1.1, 10.3, 7.1))
    f.axes("", "", grid=True, xticks=[100, 200, 300, 400, 500], xticklabels=["100", "200", "300", "400", "500"], yticks=[-500, 0, 500, 1000], yticklabels=["−500", "0", "500", "1000"])
    c.segment(f(40, 0), f(540, 0), color="muted", width=0.9)
    for key, colour, words in (("HF_Eh", HF, ("HF",)), ("MP2_Eh", WAVE, ("MP2",)), ("all_Eh", INK, ("both", "determinants"))):
        at = [f(float(r["R_bohr"]) * BOHR, (float(r[key]) - TWO) * KJ) for r in data]
        c.path(at, color=colour, width=1.3)
        for p in at:
            computed(c, p, colour, r=1.7)
        lines(c, 10.55, at[-1][1], *words, pos="right", color=colour)
    c.text((0.05, 7.4), STRUT + "energy, kJ/mol", pos="right", gap=0)
    c.text((6.0, 0.25), STRUT + "distance of the nuclei, pm")
