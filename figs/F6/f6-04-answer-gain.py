"""F6, Chapter 4, fig:phg-answer-gain. The full gain of five metals from their formulas."""

from _f6_04 import GREY, TODAY, box, ch, figure, gain, page, say, tint


BARS = (("magnesium", "MgO", gain("Mg", 1, 1)), ("iron", "Fe2O3", gain("Fe", 2, 3)), ("tin", "SnO2", gain("Sn", 1, 2)), ("zinc", "ZnO", gain("Zn", 1, 1)), ("lead", "PbO", gain("Pb", 1, 1)))
assert [round(v, 1) for _, _, v in BARS] == [65.8, 43.0, 27.0, 24.5, 7.7]


@figure("f6-04-answer-gain", size=(4.5, 2.3), aspect="auto", kind="graph",
        alt="Five bars in percent: magnesium 65.8, iron 43.0, tin 27.0, zinc 24.5, lead 7.7.")
def answer_gain(c):
    page(c, 4.5, 2.3)
    at = lambda v: 3.3 + 0.104 * v
    for k, (name, formula, value) in enumerate(BARS):
        y = 5.35 - 0.92 * k
        say(c, 3.1, y, f"{name}, {ch(formula)}", pos="left")
        box(c, at(0), y - 0.3, at(value), y + 0.3, tint(TODAY, 0.55), TODAY, 1.0)
        say(c, at(value) + 0.15, y, f"{value:.1f}", pos="right", color=TODAY)
    c.path([(at(0), 1.1), (at(74), 1.1)], color=GREY, width=1.0)
    for v in range(0, 71, 10):
        c.segment((at(v), 1.02), (at(v), 1.18), color=GREY, width=1.0)
        say(c, at(v), 0.72, str(v), color=GREY)
    say(c, at(35), 0.28, "full gain in percent of the metal", color=GREY)
