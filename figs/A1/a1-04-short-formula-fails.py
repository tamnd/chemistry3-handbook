"""A1, Chapter 4, fig:spc-short-fails. The pH of ethanoic acid from 1 mol/L to 1e-10 mol/L, by the whole line and by the short formula."""

from _a1_04 import ANALYTE, GREY, PKA, STRUT, WRONG, page, solve

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ACID = PKA["ethanoic acid"]
DOTS = [(x, solve([(ACID, 10.0 ** -x, 0)])) for x in (1, 3, 5, 7)]
assert [round(p, 2) for _, p in DOTS] == [2.88, 3.91, 5.15, 6.79]
assert round((ACID[0] + 10) / 2, 1) == 7.4 and max(solve([(ACID, 10 ** (-k / 4), 0)]) for k in range(41)) < 7


@figure("a1-04-short-formula-fails", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The pH from 2 to 8 against the concentration, which falls from 1 to 10^-10 mol/L to the right. The curve of the whole line climbs from 2.4 and bends to a level "
            "line at 7. The dashed straight line of the short formula leaves it near 10^-4 and goes on through 7 to 7.4.")
def fails(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 10), (2, 8), box=(1.0, 1.25, 12.9, 5.75))
    c.text((0.55, 6.25), "pH", color="mutedtext")
    f.axes("", "", "", "", xticks=range(0, 11, 2), xticklabels=("1", *(f"$10^{{-{k}}}$" for k in (2, 4, 6, 8, 10))), yticks=range(2, 9), grid=True)
    c.segment(f(0, 7), f(10, 7), color=GREY, width=1.2)
    c.text((f(0.2, 0)[0], f(0, 7)[1] + 0.28), STRUT + "pure water", pos="right", color=GREY)
    f.curve(lambda x: (ACID[0] + x) / 2, color=WRONG, width=1.8, dash="dashed")
    f.curve(lambda x: solve([(ACID, 10 ** -x, 0)]), color=ANALYTE, width=2.6, n=160)
    for x, p in DOTS:
        c.circle(f(x, p), 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
    c.text(f(8.0, 5.6), STRUT + "short formula", color=WRONG)
    c.text(f(4.7, 6.1), STRUT + "the whole line", color=ANALYTE)
    c.text(((f(0, 0)[0] + f(10, 0)[0]) / 2, 0.35), STRUT + "ethanoic acid, mol/L", color="mutedtext")
