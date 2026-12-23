"""P4, Chapter 1, fig:rat-error-slope-of-the-signal. Two invented runs on two scales, in milligrams and in millimoles."""

from _p4_01 import CO2, FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

H2 = 2.016                                             # g/mol
MG = (5.0, 10.0)                                       # mg/s; invented
MMOL = (MG[0] / H2, MG[1] / CO2)
assert round(MMOL[0] / MMOL[1]) == 11


@figure("p4-01-error-slope-of-the-signal", size=(FULL, 2.4), kind="graph",
        alt="Two graphs over 20 seconds. Left, the loss in milligrams: hydrogen reaches 100 and carbon dioxide 200. Right, the same two runs "
            "in millimoles: hydrogen reaches 50 and carbon dioxide only 4.5.")
def slopes(c):
    page(c, FULL, 2.4)
    for x0, s, top, step, y, unit in ((1.1, MG, 200, 50, "\\text{loss}", "mg"), (8.0, MMOL, 60, 20, "n", "mmol")):
        f = frame(c, (0, 20), (0, top), (x0, 0.85, x0 + 4.4, 5.3))
        f.axes("t", y, "s", unit, xticks=range(0, 21, 5), yticks=range(0, top + 1, step), over=0.3)
        for v, colour, words, dash in ((s[0], USED, "hydrogen", None), (s[1], HIDDEN, "carbon dioxide", "dashed")):
            c.segment(f(0, 0), f(20, 20 * v), color=colour, width=1.6, dash=dash)
        c.text(f(13, 13 * s[0]), "hydrogen", pos="below right" if top == 200 else "above left", gap=4, color=USED)
        c.text(f(12, 12 * s[1]), "carbon dioxide", pos="above left" if top == 200 else "above", gap=5, color=HIDDEN)
