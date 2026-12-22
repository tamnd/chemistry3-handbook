"""F2, Chapter 5, fig:mak-label-in-a-month. Four bottles in a cupboard, for a check question. The people are not real ones."""

from _f2_05 import PALE, STEEL, WATER, tint

from chb.figlib import FULL, figure

BOTTLES = [("A", ["salt solution", "", "14 Feb 2026", "A. Lim"]), ("B", [r"$\mathrm{NaCl}$", "0.150 mol/L", "", ""]),
           ("C", [r"$\mathrm{NaCl}$", "0.150 mol/L, 20 °C", "14 Feb 2026", "A. Lim, no hazard"]), ("D", ["new!!", "0.15", "Friday", ""])]


@figure("f2-05-label-in-a-month", size=(FULL, 2.6), kind="drawing",
        alt="Four bottles with clear liquid. A: salt solution, 14 Feb 2026, A. Lim. B: NaCl, 0.150 mol/L. C: NaCl, 0.150 mol/L, 20 degrees, 14 Feb 2026, A. Lim, no hazard. D: new, 0.15, Friday.")
def month(c):
    c.view(-3.2, 23.2, -1.5, 8.2)
    c.segment((-3.0, 0), (23.0, 0), color=STEEL, width=1.6)
    for i, (name, lines) in enumerate(BOTTLES):
        x = 6.65 * i
        c.path([(x - 2.7, 0), (x + 2.7, 0), (x + 2.7, 4.9), (x - 2.7, 4.9)], closed=True, color=None, fill=PALE)
        c.segment((x - 2.7, 4.9), (x + 2.7, 4.9), color=WATER, width=0.8)
        c.path([(x - 1.1, 7.2), (x - 1.1, 6.4), (x - 2.7, 5.5), (x - 2.7, 0), (x + 2.7, 0), (x + 2.7, 5.5), (x + 1.1, 6.4), (x + 1.1, 7.2)], width=1.1)
        c.rounded_rect(x - 1.3, 6.9, x + 1.3, 7.8, 0.12, fill=tint(STEEL, 0.4), width=0.8)
        c.rounded_rect(x - 2.5, 0.7, x + 2.5, 4.4, 0.12, fill="white", color=STEEL, width=0.7)
        for j, words in enumerate(lines):
            if words:
                c.text((x, 3.85 - 0.87 * j), words, size="footnotesize", gap=0)
        c.text((x, -0.25), name, pos="below")
