"""Q2, Chapter 12, fig:err-points-and-line. All 74 molecules, computed against measured."""
from _q2_12 import ALL, FULL, HF, KINDS, STRUT, figure, frame, legend, lines, mark, num, page


@figure("q2-12-points-and-line", size=(FULL, 3.5), kind="graph",
        alt="Computed against measured energies for 74 molecules, from minus 26 to 15 kJ/mol, with the line of equal values. The alcohols lie about 6 above the line, the alkenes about 4 above it, the esters mostly below it, and the alkanes, ketones and molecules with a benzene ring near it.")
def chart(c):
    page(c, FULL, 3.5)
    f = frame(c, (-26, 16), (-26, 16), (1.4, 1.3, 9.0, 8.6))
    t = (-20, -10, 0, 10)
    f.axes("", "", xticks=t, yticks=t, xticklabels=[num(v, 0) for v in t], yticklabels=[num(v, 0) for v in t], grid=True, over=0)
    lines(c, 5.2, 0.4, "measured, kJ/mol")
    lines(c, 9.35, 8.3, "computed, kJ/mol", pos="right", color="muted", size="footnotesize")
    c.path([f(-26, -26), f(16, 16)], color="ink", width=1.0)
    for r in ALL:
        mark(c, f(r["measured"], r["computed"]), r["kind"])
    legend(c, 9.55, 5.9, step=0.62)
    c.text(f(-17, -21.5), STRUT + "computed too low", pos="right", gap=0, color="muted", size="footnotesize")
    c.text(f(-24.5, -3.5), STRUT + "computed too high", pos="right", gap=0, color="muted", size="footnotesize")
