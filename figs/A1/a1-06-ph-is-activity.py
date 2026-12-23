"""A1, Chapter 6, fig:act-ph. The flask of 1955 with two questions: the activity and the concentration of hydronium."""

from _a1_06 import ANALYTE, PRODUCT, STRUT, beaker, davies, ion, meter, page, probe
from _a1_ideas import box, link, point

from chb.figlib import FULL, figure

ACT = 10 ** -5.08
CONC = ACT / davies(1, 0.1)
assert f"{ACT:.1e} {CONC:.2e}" == "8.3e-06 1.06e-05"


@figure("a1-06-ph-is-activity", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A flask with a meter that reads pH 5.08. How eager are the hydronium ions? The activity is 8.3 times ten to the minus 6. How many are there? The concentration is 1.06 times "
            "ten to the minus 5 mol/L.")
def two(c):
    page(c, FULL, 2.45)
    beaker(c, 2.4, 0.4, 3.2, 3.4, 0.76)
    probe(c, 1.6, 4.55, 0.95)
    c.path([(1.6, 4.55), (1.6, 4.95), (2.4, 4.95), (2.4, 5.1)], color="ink", width=1.0)
    meter(c, 2.4, 5.52, "pH 5.08")
    for x, y, z in ((2.4, 1.0, 1), (3.3, 2.4, 1), (2.6, 2.1, -1), (3.6, 1.2, -1), (2.95, 1.55, 1), (2.25, 2.65, 1)):
        ion(c, x, y, z, 0.17)
    a = box(c, 9.5, 4.55, 7.2, 1.7, ["How eager are the hydronium ions?", r"$a = 10^{-5.08} = 8.3 \times 10^{-6}$"], ANALYTE, line=0.7)
    b = box(c, 9.5, 1.55, 7.2, 1.7, ["How many of them are in a litre?", r"$8.3 \times 10^{-6} / 0.782 = 1.06 \times 10^{-5}$ mol/L"], PRODUCT, line=0.7)
    link(c, point(3.0, 5.2, 1.0, 0.6), a)
    link(c, a, b, r"divide by $\gamma$")
