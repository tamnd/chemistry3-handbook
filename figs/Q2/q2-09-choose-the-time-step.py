"""Q2, Chapter 9, fig:spr-choose. The total energy of the 108 balls over ten picoseconds for three steps."""

from _q2_09 import FIELD, FULL, HYBRID, WARN, XTB, argon, graph, page, through, words

from chb.figlib import figure


@figure("q2-09-choose-the-time-step", size=(FULL, 2.6), kind="graph",
        alt="The change of the total energy of a ball over ten picoseconds. With steps of 10 femtoseconds the line lies on zero. "
            "With 40 femtoseconds it shakes by a few thousandths of a kilojoule per mole. With 60 femtoseconds it shakes by up to a tenth. "
            "A dashed line goes straight up at the start: steps of 80 femtoseconds.")
def fig(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.6, 1.5, 10.0, 5.5), (0, 10), (-0.02, 0.1), (0, 2, 4, 6, 8, 10), (0, 0.05, 0.1), "time / ps", "total energy minus start / (kJ/mol for each ball)", xat=-0.02)
    t = argon("traces")
    runs = {k: [(r["time_ps"], r["total_minus_start_kJ_mol"]) for r in t if r["run"] == k] for k in (10, 40, 60, 80)}
    assert max(abs(e) for _, e in runs[10]) < 0.001 and 0.012 < max(e for _, e in runs[40]) < 0.014 and 0.09 < max(e for _, e in runs[60]) < 0.1
    through(c, f, runs[60], color=HYBRID, width=1.0)
    through(c, f, runs[40], color=XTB, width=1.4)
    through(c, f, runs[10], color=FIELD, width=2.0)
    through(c, f, runs[80], color=WARN, width=1.6, dash="dashed")
    for y, s, hue in ((5.2, "80 fs: flies away", WARN), (4.0, "60 fs", HYBRID), (2.75, "40 fs", XTB), (2.05, "10 fs", FIELD)):
        words(c, 10.3, y, s, pos="right", color=hue)
