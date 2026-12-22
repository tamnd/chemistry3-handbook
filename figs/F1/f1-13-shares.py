"""F1, Chapter 13, fig:num-shares. The four forms of citric acid against the pH."""

from _f1_13 import CITRIC, FOURTH, MINUS, PLUS, ROOT, forms

from chb.figlib import figure
from chb.figlib import physics as ph

NAMES = (r"\mathrm{H_3Cit}", r"\mathrm{H_2Cit^-}", r"\mathrm{HCit^{2-}}", r"\mathrm{Cit^{3-}}")
AT = ((1.35, "above right"), (3.67, "above"), (5.03, "above"), (7.0, "below right"))
assert round(max(forms(10 ** -(p / 100))[1] for p in range(0, 800)), 2) == 0.72
assert round(max(forms(10 ** -(p / 100))[2] for p in range(0, 800)), 2) == 0.69


@figure("f1-13-shares", size=(4.6, 2.7), kind="graph",
        alt="Shares of the four forms of citric acid against pH from 0 to 8. The whole acid falls from 1 around pH 3. The ion with one "
            "charge has its top of 0.72 at pH 3.7, the ion with two charges its top of 0.69 at pH 5.0, and the ion with three charges rises "
            "around pH 5.7. The curves overlap everywhere between pH 2 and 7.")
def shares(c):
    f = ph.Frame(c, (0, 8), (0, 1), box=(0, 0, 12, 6))
    f.axes(r"\mathrm{pH}", r"\mathrm{share}", "", "", xticks=range(0, 9), yticks=(0, 0.5, 1), over=0.3)
    for j, colour in enumerate((PLUS, MINUS, FOURTH, ROOT)):
        c.curve(f.fn(lambda p, j=j: forms(10 ** -p)[j]), color=colour, width=1.8)
        x, side = AT[j]
        c.label(f(x, forms(10 ** -x)[j]), NAMES[j], pos=side, color=colour, gap=4)
    for p in CITRIC:
        c.path([f(p, 0), f(p, 0.5)], color="muted", width=0.8, dash="dashed")
