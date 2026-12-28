"""Q2, Chapter 12, fig:err-lab-kinds. The errors of all 74 molecules by the number of carbon atoms."""
from _q2_12 import ALL, FULL, STRUT, count, figure, frame, legend, lines, mark, num, page


@figure("q2-12-lab-errors-by-kind", size=(FULL, 3.4), kind="graph",
        alt="Errors against the number of carbon atoms from 1 to 12. Alcohols fall slowly from 6.7 to 5.0, alkenes stay near 4.2, alkanes fall from 2 to 0.5, molecules with a benzene ring stay near 0.4, ketones fall from 1.5 to minus 1, and esters scatter between minus 5.5 and 0.2.")
def chart(c):
    page(c, FULL, 3.4)
    f = frame(c, (0, 13), (-6.5, 8), (1.3, 1.3, 9.0, 7.9))
    t = (-6, -4, -2, 0, 2, 4, 6, 8)
    f.axes("", "", xticks=range(0, 13, 2), yticks=t, yticklabels=[num(v, 0) for v in t], grid=True, over=0)
    c.segment(f(0, 0), f(13, 0), color="ink", width=0.9)
    for r in ALL:
        mark(c, f(count(r["formula"], "C"), r["d"]), r["kind"])
    lines(c, 5.15, 0.4, "number of carbon atoms")
    lines(c, 0.3, 8.3, "error, kJ/mol", pos="right", color="muted", size="footnotesize")
    legend(c, 9.6, 6.2, step=0.65)
