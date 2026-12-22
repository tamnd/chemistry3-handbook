"""F2, Chapter 9, fig:tlc-lab-walk-result. Six simulated strips: the spread from strip to strip against the ruler."""

from _f2_09 import BLUE, YELLOW, page
from _f2_09_labs import ratios

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

R = ratios()
assert R == {"water": ([0.72, 0.68, 0.77], [0.51, 0.47, 0.54]), "salt": ([0.56, 0.63, 0.61], [0.45, 0.52, 0.50])}


@figure("f2-09-lab-walk-result", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Six simulated strips. In water the blue has 0.72, 0.68 and 0.77, and the yellow 0.51, 0.47 and 0.54. In salt water the blue has 0.56, 0.63 and 0.61, and the yellow 0.45, 0.52 and 0.50. The bars of the ruler are far shorter than the differences between the strips.")
def lab_walk_result(c):
    f = ph.Frame(c, (0, 7), (0.3, 0.9))
    f.axes("", "", xticks=[], yticks=[0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], over=(0.1, 0.02))
    for liquid, x0 in (("water", 1), ("salt", 4.5)):
        for i in range(3):
            x = x0 + 0.75 * i
            c.segment(f(x, R[liquid][1][i]), f(x, R[liquid][0][i]), color="muted", width=0.6, dash="dotted")
            for v, colour, square in ((R[liquid][0][i], BLUE, False), (R[liquid][1][i], YELLOW, True)):
                c.segment(f(x, v - 0.012), f(x, v + 0.012), color=colour, width=1.6)
                if square:
                    a, b = f(x - 0.06, v - 0.009), f(x + 0.06, v + 0.009)
                    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, fill="white", color=colour, width=1.2)
                else:
                    f.point(x, v, color=colour, r=2.6)
            c.text(f(x, 0.265), str(i + 1 + (3 if liquid == "salt" else 0)), gap=0, size="footnotesize")
        c.text(f(x0 + 0.75, 0.205), "water" if liquid == "water" else "water with salt", gap=0, size="small")
    c.text(f(3.45, 0.73), "blue", gap=0, size="footnotesize")
    c.text(f(3.45, 0.5), "yellow", gap=0, size="footnotesize")
    c.text(f(0.1, 0.945), r"$R_\mathrm{f}$", pos="right", gap=0)
