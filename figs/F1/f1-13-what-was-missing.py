"""F1, Chapter 13, fig:num-what-was-missing. The pH of lemon juice with more and more on the scales, and the list of measured values."""

from _f1_13 import CITRIC, MINUS, OTHER_SETS, OTHERS, PLUS, POTASSIUM, ROOT, ph_of_juice

from chb.figlib import FULL, figure

ROWS = ((0.0, PLUS, "only citric acid"), (POTASSIUM, MINUS, "with potassium"), (POTASSIUM + OTHERS, ROOT, "with calcium|and magnesium too"))
ENDS = (("1.64", "2.03"), ("1.89", "2.56"), ("1.97", "2.67"))


@figure("f1-13-what-was-missing", size=(FULL, 2.4), kind="graph",
        alt="A scale of pH from 1.5 to 2.8. A shaded band from 2.0 to 2.6 is marked: measured. The computed pH with only citric acid is 1.79, left of the band. "
            "With potassium it is 2.14, and with calcium and magnesium too it is 2.23, both inside the band. Thin bars show how far other sets of constants move each point.")
def what_was_missing(c):
    def at(p):
        return 4.6 + 12.4 * (p - 1.5) / 1.3
    c.polygon([(at(2.0), 0), (at(2.6), 0), (at(2.6), 5.4), (at(2.0), 5.4)], fill="light", color="none", width=0)
    c.text((at(2.3), 5.4), "measured", pos="above", gap=3)
    c.path([(at(1.5), 0), (at(2.8), 0)], width=1.0)
    for p in (1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8):
        c.path([(at(p), 0), (at(p), -0.15)], width=1.0)
        c.text((at(p), -0.15), f"{p:.1f}", pos="below", gap=3)
    c.text((at(2.8), 0), "pH", pos="right", gap=10)
    for i, (extra, col, words) in enumerate(ROWS):
        y = 4.4 - 1.6 * i
        p = ph_of_juice(0, extra)
        all_sets = [ph_of_juice(0, extra, s) for s in (CITRIC, *OTHER_SETS)]
        assert (f"{min(all_sets):.2f}", f"{max(all_sets):.2f}") == ENDS[i]
        c.path([(at(min(all_sets)), y), (at(max(all_sets)), y)], color=col, width=1.0)
        for q in (min(all_sets), max(all_sets)):
            c.path([(at(q), y - 0.16), (at(q), y + 0.16)], color=col, width=1.0)
        c.points([(at(p), y)], color=col, r=4)
        c.text((at(p), y + 0.05), f"{p:.2f}", pos="above", gap=5, color=col)
        lines = words.split("|")
        for k, w in enumerate(lines):
            c.text((4.3, y + 0.29 * (len(lines) - 1) - 0.58 * k), w, pos="left", gap=0, color=col)
    c.view(-0.4, 18.6, -1.0, 6.3)
