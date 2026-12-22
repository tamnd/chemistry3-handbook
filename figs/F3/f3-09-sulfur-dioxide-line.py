"""F3, Chapter 9, fig:fit-sulfur-dioxide-line. The five gas standards, their line, and C05 read back."""

from _f3_09 import CYL, FRACTION, LINE, ORDER, RATIO, REST, SO2, dots, frame, near, straight

from chb.figlib import WIDE, figure

X0 = (CYL - SO2.a) / SO2.b
assert near(X0, 49.52, 2) and near(SO2.xm + (CYL - SO2.ym) / SO2.b, X0, 9)        # both ways to write the read-back


@figure("f3-09-sulfur-dioxide-line", size=(WIDE, 2.8), kind="graph",
        alt="The ratio against the fraction of sulfur dioxide. Five standards from 39.9 to 60.1 micromoles in a mole lie on a line. "
            "From the ratio 0.9918 on the vertical axis an arrow goes across to the line and then down to 49.52.")
def sulfur_dioxide_line(c):
    f = frame(c, (36, 64), (0.7, 1.3), (0, 0, 9.0, 5.8), x="x", y="y", xunit="µmol/mol", xticks=(40, 45, 50, 55, 60),
              yticks=(0.8, 0.9, 1.0, 1.1, 1.2), xat=0.7)
    straight(f, SO2.a, SO2.b, 36.5, 63.5)
    c.arrow(f(36, CYL), f(X0 - 0.1, CYL), color=REST, width=1.0)
    c.arrow(f(X0, CYL), f(X0, 0.702), color=REST, width=1.0)
    dots(f, [FRACTION[k] for k in ORDER], [RATIO[k] for k in ORDER])
    for k in ORDER:
        c.text(f(FRACTION[k], RATIO[k]), k, pos="below right", size="footnotesize", gap=3)
    c.label(f(36.6, CYL), "0.9918", pos="above right", color=REST, gap=2)
    c.label(f(X0, 0.745), "49.52", pos="right", color=REST, gap=4)
