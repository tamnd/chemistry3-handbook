"""Q1, Chapter 13, fig:scf-walk-the-circle. Six rounds for HeH+: the electrons at the helium, and the energy."""
from _q1_13 import FULL, HEH, PATH, SQUARE, TOTAL, R, at_first, energy, frame, num, page

from chb.figlib import figure


@figure("q1-13-walk-the-circle", size=(FULL, 2.7), kind="graph",
        alt="Two graphs against the number of rounds done, one to six. Left, the number of electrons at the helium: 1.844, 1.567, 1.533, and then 1.530 three times. "
            "Right, the energy with the nuclei in hartree: minus 2.7750, minus 2.8596, and then minus 2.8607. In both graphs the last points lie on a dashed level line.")
def rounds(c):
    page(c, FULL, 2.7)
    at = [at_first(HEH, p) for p in PATH[:6]]
    e = [energy(HEH, p) + 2 / R for p in PATH[:6]]
    assert [round(x, 3) for x in at] == [1.844, 1.567, 1.533, 1.530, 1.530, 1.530]
    assert [round(x, 4) for x in e] == [-2.7750, -2.8596, -2.8607, -2.8607, -2.8607, -2.8607]
    for x0, ys, yr, ticks, names, title, colour, shown in (
        (1.05, at, (1.4, 2.0), (1.4, 1.6, 1.8, 2.0), None, "electrons at the helium", SQUARE, 3),
        (8.0, e, (-2.88, -2.74), (-2.88, -2.84, -2.80, -2.76), ("{-}2.88", "{-}2.84", "{-}2.80", "{-}2.76"), r"energy with the nuclei, in $E_\mathrm{h}$", TOTAL, 4)):
        f = frame(c, (0.5, 6.5), yr, (x0, 1.15, x0 + 5.0, 5.75))
        f.axes("", "", xticks=range(1, 7), yticks=ticks, yticklabels=names, over=0.2)
        c.text((x0 + 2.5, 6.45), title)
        c.text((x0 + 2.5, 0.35), "rounds done")
        c.path([f(0.5, ys[-1]), f(6.5, ys[-1])], color=colour, width=0.8, dash="dashed")
        f.curve((range(1, 7), ys), color=colour, width=1.3)
        for i, y in enumerate(ys, 1):
            f.point(i, y, color=colour, r=2.4)
            if i == 1:
                c.label(f(i, y), num(y, shown), pos="right", gap=5, color=colour)
        c.label(f(2, ys[1]) + (0.05, 0.12), num(ys[1], shown), pos="above right", gap=4, color=colour)
        c.label(f(6, ys[-1]), num(ys[-1], shown), pos="below", gap=5, color=colour)
