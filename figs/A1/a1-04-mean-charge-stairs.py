"""A1, Chapter 4, fig:spc-stairs. The mean number of protons given away against the pH, for phosphoric and for citric acid."""

from _a1_04 import ANALYTE, CITRIC, PHOSPHORIC, STRUT, TITRANT, mean_charge, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert round(mean_charge(CITRIC, 5), 2) == 1.66 and round(mean_charge(CITRIC, 7.4), 2) == 2.91


@figure("a1-04-mean-charge-stairs", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The mean charge from 0 to 3 against the pH from 0 to 14. The curve of phosphoric acid climbs three steps at pH 2.15, 7.20 and 12.35, with flat pieces at 1 "
            "and 2. The dashed curve of citric acid climbs from 0 to 3 in one ramp between pH 2 and 8. A dot marks citric acid at pH 5 with 1.66.")
def stairs(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 14), (0, 3), box=(1.0, 1.05, 13.1, 5.75))
    c.text((0.3, 6.25), STRUT + r"mean charge $\bar{z}$", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=range(0, 15, 2), yticks=(0, 1, 2, 3), grid=True)
    f.curve(lambda p: mean_charge(PHOSPHORIC, p), color=TITRANT, width=2.4, n=400)
    f.curve(lambda p: mean_charge(CITRIC, p), color=ANALYTE, width=2.4, dash="dashed", n=400)
    c.circle(f(5, mean_charge(CITRIC, 5)), 0.12, n=24, fill=ANALYTE, color="white", width=0.7)
    c.text((f(5, 1.66)[0] - 0.15, f(5, 1.66)[1] + 0.1), STRUT + "pH 5: 1.66", pos="left", color=ANALYTE)
    c.text(f(7.3, 2.72), STRUT + "citric acid", pos="right", color=ANALYTE)
    c.text(f(8.7, 1.8), STRUT + "phosphoric acid", pos="right", color=TITRANT)
    c.text((7.05, 0.25), "pH", color="mutedtext")
