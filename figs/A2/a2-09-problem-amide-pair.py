"""A2, Chapter 9, fig:exh-amide-pair. The two hydrogens of an NH2 group: cold, warm, and after a drop of heavy water."""

from _a2_09 import FULL, STRUT, figure, melted, page, tag

APART = 0.60 * 500


@figure("a2-09-problem-amide-pair", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Three small proton spectra from 7.8 to 6.2 ppm. Sheet 1 has two lines at 7.3 and 6.7, each with the area 1. Sheet 2 has one line at 7.0 with the area 2. "
            "Sheet 3 is flat and has the area 0.")
def amide_pair(c):
    page(c, FULL, 2.3)
    for k, (head, rate, names) in enumerate((("room temperature", 4, ((150, "1"), (-150, "1"))), ("warm", 60000, ((0, "2"),)), ("after the drop", None, ((0, "0"),)))):
        x0 = 0.3 + 4.5 * k
        c.segment((x0, 1.2), (x0 + 3.9, 1.2), color="ink", width=0.6)
        at = lambda hz, x0=x0: x0 + (400 - hz) / 800 * 3.9
        if rate:
            melted(c, (x0, x0 + 3.9, 1.2, 4.0), APART, rate, 5.0, 400, top=0.62 if k == 0 else 1.0)
        for hz, w in names:
            c.text((at(hz), {0: 3.2, 1: 4.25, 2: 1.55}[k]), STRUT + w)
        for t in (7.5, 7.0, 6.5):
            c.tick((at((t - 7.0) * 500), 1.2), (0, 1), length=5)
            c.text((at((t - 7.0) * 500), 0.88), f"{t:.1f}", color="mutedtext")
        tag(c, x0 + 0.3, 5.3, str(k + 1))
        c.text((x0 + 0.75, 5.3), STRUT + head, pos="right", gap=0)
    c.text((6.73, 0.3), STRUT + "shift in ppm")
