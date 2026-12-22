"""F1, Chapter 13, fig:num-prob-base. The plus and the minus charge of ammonia with its salt, against the pH."""

from _f1_13 import KW, MINUS, PLUS, ROOT, halve

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

KA_NH4, ALL, CL = 10 ** -9.25, 0.20, 0.10             # NH4+ (iupac2026); mol/L of ammonia in both forms; mol/L of chloride


def plus(h):
    return h + ALL * h / (h + KA_NH4)


def minus(h):
    return CL + KW / h


PH = halve(lambda p: plus(10 ** -p) > minus(10 ** -p), 0, 14, 60)[-1][2]
assert f"{PH:.2f}" == "9.25"


@figure("f1-13-prob-base", size=(WIDE, 2.8), kind="graph",
        alt="Charge in mol/L against the pH from 6 to 13. The plus charge is level at 0.20, falls between pH 8 and 10.5 and goes to zero. The minus charge is level at 0.10 and climbs steeply after pH 12. "
            "The two curves cross once, at pH 9.25.")
def base(c):
    f = ph.Frame(c, (6, 13), (0, 0.24), box=(0, 0, 12, 6.8))
    f.axes(r"\mathrm{pH}", r"\mathrm{charge}", "", "mol/L", xticks=(6, 7, 8, 9, 10, 11, 12, 13), yticks=(0, 0.1, 0.2), over=0.2)
    c.curve(f.fn(lambda p: plus(10 ** -p), 6, 13, n=160), color=PLUS, width=1.8)
    c.curve(f.fn(lambda p: minus(10 ** -p), 6, 13, n=160), color=MINUS, width=1.8)
    c.points([f(PH, plus(10 ** -PH))], color=ROOT, r=3.4)
    c.text(f(6.3, 0.2), "plus", pos="above right", gap=4, color=PLUS)
    c.text(f(6.3, 0.1), "minus", pos="above right", gap=4, color=MINUS)
    c.text(f(PH, 0.1), "pH 9.25", pos="above right", gap=7, color=ROOT)
    c.view(-1.4, 13.6, -0.8, 7.8)
