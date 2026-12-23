"""A2, Chapter 2, fig:mas-average. The molar mass is a mean, and at the mean of chloromethane stands no ion."""

from _a2_02 import FULL, GREY, STRUT, figure, mass, page, record, tex


@figure("a2-02-average-is-nowhere", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="Two pieces of mass spectra. Left, chloromethane: bars at 50 with 100 and at 52 with 33, and small ones at 47 to 51. A dashed "
            "line at 50.49 stands where there is no bar. Right, dibromomethane: bars at 172, 174 and 176, the middle one the tallest, "
            "and the dashed line at 173.83 almost on it.")
def average(c):
    page(c, FULL, 2.8)
    for k, (name, formula, words, lo, hi, mean, ticks) in enumerate((
            ("CH3CL", "CH3Cl", "chloromethane", 46, 54, 50.49, range(47, 54)), ("CH2BR2", "CH2Br2", "dibromomethane", 170, 178, 173.83, range(171, 178)))):
        x0 = 0.3 + 6.8 * k
        peaks = [p for p in record(name, 0.5) if lo < p[0] < hi]
        most = max(h for _, h in peaks)
        s = mass(c, (x0, x0 + 6.05, 1.25, 5.0), [(m, 100 * h / most) for m, h in peaks], lo, hi, ticks, width=3.0, mark=False)
        c.segment((s.x(mean), 1.25), (s.x(mean), 5.6), color="ink", width=1.2, dash="dashed")
        c.text((s.x(mean) + (0.15 if k == 0 else -0.35), 5.85), STRUT + f"{mean} g/mol", pos="right" if k == 0 else "center", gap=0)
        c.text((x0, 6.65), STRUT + words + ", " + tex(formula), pos="right", gap=0)
    c.segment((6.6, 0.3), (6.6, 6.8), color=GREY, width=0.4)
