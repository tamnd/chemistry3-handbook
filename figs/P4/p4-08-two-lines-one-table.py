"""P4, Chapter 8, fig:pas-two-lines-one-table. The five constants of 1921 on the axes of Arrhenius and of Eyring."""

from _p4_08 import FULL, GAS, INK, N2O5, PASS, R, SMALL, WAY, dots, frame, page, text

from chb.figlib import figure

H = 2.75
RT = R / GAS.xm / 1e3
assert round(RT, 1) == 2.6 and round(N2O5.e - GAS.dh, 1) == 2.6


@figure("p4-08-two-lines-one-table", size=(FULL, H), kind="graph",
        alt="Two graphs of the same five points against 1000 over T. Left, the logarithm of k, with the activation energy 103.6 kilojoules per mole. Right, the logarithm of k over T, with "
            "the enthalpy 101.0. Both show a straight falling line.")
def two(c):
    page(c, FULL, H)
    for x0, y, line, k, name, head, val in ((0.95, N2O5.y, N2O5.ln, WAY, r"\ln k", "Arrhenius", rf"E_\mathrm{{a}} = {N2O5.e:.1f}\,\mathrm{{kJ/mol}}"),
                                            (7.65, GAS.y, GAS.line, PASS, r"\ln(k/T)", "Eyring", rf"\Delta H^\ddagger = {GAS.dh:.1f}\,\mathrm{{kJ/mol}}")):
        top = -4 if y is N2O5.y else -10
        f = frame(c, (2.9, 3.4), (top - 7, top), (x0, 0.95, x0 + 3.8, 5.7))
        f.axes("1000/T", name, r"\mathrm{K}^{-1}", "", xticks=(2.9, 3.0, 3.1, 3.2, 3.3, 3.4), xticklabels=("2.9", "", "3.1", "", "3.3", ""),
               yticks=range(top - 7, top + 1), yticklabels=[str(v).replace("-", "$-$") if v % 2 == 0 else "" for v in range(top - 7, top + 1)], over=0.2)
        f.curve(lambda x, line=line: line(x / 1e3), 2.91, 3.39, color=k, width=1.6)
        dots(c, f, GAS.x * 1e3, y, INK, 2.1)
        text(c, x0 + 3.75, 5.45, head, k, "left", gap=0)
        c.label((x0 + 0.25, 1.45), val, pos="right", gap=0, color=k)
