"""F1, Chapter 13, fig:num-two-curves-cross. The plus and the minus charge in lemon juice with soda, against the pH."""

from _f1_13 import C_LEMON, KW, LEMON, MINUS, PLUS, ROOT, charge

from chb.figlib import figure
from chb.figlib import physics as ph


@figure("f1-13-two-curves-cross", size=(4.6, 2.9), kind="graph",
        alt="Charge in mol per litre against pH from 0 to 8. The plus charge falls from 1.5 at pH 0 to a level of 0.50 from pH 2 on. The "
            "minus charge rises from 0 to 0.75. The two cross once, at pH 5.03.")
def two_curves_cross(c):
    f = ph.Frame(c, (0, 8), (0, 1), box=(0, 0, 12, 7))
    f.axes(r"\mathrm{pH}", r"\mathrm{charge}", "", "mol/L", xticks=range(0, 9), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.3)
    c.curve(f.fn(lambda p: 10 ** -p + 0.5, 0.302), color=PLUS, width=1.8)
    c.curve(f.fn(lambda p: C_LEMON * charge(10 ** -p) + KW / 10 ** -p), color=MINUS, width=1.8)
    p = LEMON[4]
    assert f"{p:.2f}" == "5.03"
    c.helper(f(p, 0), f(p, 0.5))
    c.points([f(p, 0.5)], color=ROOT, r=3.2)
    c.text(f(p, 0.5), "5.03", pos="below right", gap=5, color=ROOT)
    c.text(f(0.95, 0.72), "plus: hydrogen ions and sodium", pos="right", gap=0, color=PLUS)
    c.text(f(5.9, 0.62), "minus: citrate", pos="right", gap=0, color=MINUS)
