"""Q2, Chapter 2, fig:lev-neon. Two neon atoms by four methods. Data: data/Q2/small-pairs, neon.csv."""
from _q2_02 import FULL, HF, HYBRID, STRUT, WAVE, computed, figure, frame, page, table

LINES = (("HF_J_mol", "HF", HF, "solid"), ("B3LYP_J_mol", "B3LYP", HYBRID, "dashed"), ("B3LYP_D4_J_mol", "B3LYP-D4", HYBRID, "solid"), ("CCSD_T_J_mol", "CCSD(T)", WAVE, "solid"))
LOW, HIGH = -500, 500


@figure("q2-02-two-neon-far-apart", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with the distance of two neon atoms from 260 to 600 picometres to the right and the energy in joules per mole upwards. The curves of HF and of B3LYP lie above zero everywhere. "
            "The curves of B3LYP-D4 and CCSD(T) have a valley near 310 picometres.")
def neon(c):
    page(c, FULL, 3.0)
    data = table("small-pairs", "neon")
    f = frame(c, (255, 605), (LOW, HIGH), (1.7, 1.1, 10.8, 7.1))
    f.axes("", "", grid=True, xticks=[300, 400, 500, 600], xticklabels=["300", "400", "500", "600"], yticks=[-400, -200, 0, 200, 400], yticklabels=["−400", "−200", "0", "200", "400"])
    c.segment(f(255, 0), f(605, 0), color="muted", width=0.9)
    for i, (key, name, colour, dash) in enumerate(LINES):
        at = [f(float(r["distance_pm"]), float(r[key])) for r in data if LOW < float(r[key]) < HIGH]
        c.path(at, color=colour, width=1.3, dash=dash)
        for p in at:
            computed(c, p, colour, r=1.8)
        c.segment((7.2, 6.7 - 0.5 * i), (8.0, 6.7 - 0.5 * i), color=colour, width=1.6, dash=dash)
        c.text((8.15, 6.7 - 0.5 * i), STRUT + name, pos="right", gap=0, color=colour)
    c.text((0.05, 7.4), STRUT + "energy, J/mol", pos="right", gap=0)
    c.text((6.2, 0.25), STRUT + "distance of the nuclei, pm")
