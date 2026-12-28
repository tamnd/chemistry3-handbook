"""T3, Chapter 10, fig:lca-turns. The still picture of the moving figure: two roads against the share of solvent that comes back."""

from _t3 import GONE, GREY, MASS, page, says, words
from _t3_10 import NEW, OLD, Paper, dot, road

from chb.figlib import figure


@figure("t3-10-lca-milestone-turns", size=(5.3, 3.4), kind="graph", aspect="auto",
        alt="Two falling lines, kilograms of carbon dioxide equivalent against the share of solvent that comes back. The older road falls from 148 to 15.7, the road of 1992 from 59.5 to 6.7. Both marks stand at 80 percent: 42.1 and 17.3. A dashed line at 42.1 meets the newer road at 33 percent.")
def fig(c):
    page(c, 5.3, 3.4)
    f = Paper(c, (1.6, 13.0), (1.6, 7.6), (0, 100), (0, 150))
    f.left([0, 50, 100, 150], "kg CO$_2$e for 1 kg of product")
    f.bottom([0, 20, 40, 60, 80, 100], "percent of the solvent that comes back")
    c.segment(f.at(0, road("older", back=0)["climate"]), f.at(100, road("older", back=1)["climate"]), color=GONE, width=1.8)
    c.segment(f.at(0, road("newer", back=0)["climate"]), f.at(100, road("newer", back=1)["climate"]), color=MASS, width=1.8, dash="dashed")
    a, b = f.at(33, OLD["climate"]), f.at(80, OLD["climate"])
    c.segment(a, b, color=GREY, width=0.9, dash="dotted")
    dot(c, b, colour=GONE)
    dot(c, f.at(80, NEW["climate"]), "square", colour=MASS)
    dot(c, a, "ring", colour=MASS)
    words(c, b[0] + 0.2, b[1] + 0.3, f"{OLD['climate']:.1f}", pos="right")
    words(c, b[0] + 0.1, f.at(80, NEW["climate"])[1] - 0.32, f"{NEW['climate']:.1f}", pos="left")
    words(c, a[0] - 0.1, a[1] - 0.35, "33\\%", pos="left")
    words(c, 5.6, 6.7, "older road", pos="right", colour=GONE)
    words(c, 1.9, 3.1, "road of 1992", pos="right", colour=MASS)
    says(c, 13.2, 0.28, "computed with our round numbers")
