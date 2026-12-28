"""Q2, Chapter 8, fig:sur-acetamide. Gibbs energies of hydration against the number of hydrogen bonds, from data/Q2/hydration-12."""
from _q2_08 import FORCE, FULL, by_others, figure, frame, lines, measured, page, rows

# hydrogen bonds that the molecule can take (two for each oxygen atom) and give (one for each H at oxygen or nitrogen)
BONDS = {"methane": 0, "butane": 0, "benzene": 0, "toluene": 0, "dimethyl ether": 2, "ethanal": 2, "acetone": 2, "methanol": 3, "ethanol": 3, "acetamide": 4}


@figure("q2-08-acetamide-stands-out", size=(FULL, 3.2), kind="graph", 
        alt="A graph of the Gibbs energy of hydration, from −50 to 10 kJ/mol, against the number of hydrogen bonds. Without any: methane and butane near 8, benzene and toluene near −4. With two: dimethyl ether at −8, ethanal and acetone near −15. With three: methanol and ethanol near −21. With four: acetamide at −41. Beside each filled circle, a triangle for the full box.")
def chart(c):
    page(c, FULL, 3.2)
    m = {r["molecule"]: float(r["measured_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    d = {r["molecule"]: float(r["moving_water_kJ_per_mol"]) for r in rows("Q2", "hydration-12", "extract", "measured.csv")}
    f = frame(c, (-0.5, 5), (-50, 15), (1.5, 1.2, 12.9, 7.2))
    f.axes("", "", xticks=(0, 1, 2, 3, 4), yticks=(-50, -40, -30, -20, -10, 0, 10), over=0)
    c.segment(f(-0.5, 0), f(5, 0), color="muted", width=0.8)
    for k in sorted(set(BONDS.values())):
        who = [n for n in BONDS if BONDS[n] == k]
        print(k, "measured %.1f computed %.1f" % (sum(m[n] for n in who) / len(who), sum(d[n] for n in who) / len(who)))
        for n in who:
            measured(c, f(k - 0.06, m[n]), r=2.4)
            by_others(c, f(k + 0.06, d[n]), FORCE)
    for n, x, y in (("methane, butane", 0, 8.4), ("benzene, toluene", 0, -3.8), ("dimethyl ether", 2, -8), ("ethanal, acetone", 2, -15.3), ("methanol, ethanol", 3, -21), ("acetamide", 4, -40.6)):
        c.text(f(x + (0.13 if x != 2 else -0.13), y), r"\strut " + n, pos="right" if x != 2 else "left", gap=2, size="footnotesize")
    lines(c, 7.2, 0.4, "hydrogen bonds that the molecule can take or give")
    lines(c, 0.3, 7.75, "Gibbs energy of hydration, kJ/mol", pos="right", size="footnotesize", color="muted")
    measured(c, (2.0, 2.1), r=2.4)
    lines(c, 2.2, 2.1, "measured", pos="right")
    by_others(c, (2.0, 1.6), FORCE)
    lines(c, 2.2, 1.6, "full box", pos="right", color=FORCE)
