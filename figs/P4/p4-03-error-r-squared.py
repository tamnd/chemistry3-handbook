"""P4, Chapter 3, fig:hon-error-r-squared. The line of note 4 and the bow that it leaves."""

from _p4_03 import BACK, EARLY, END, FULL, NOTE4, P26, T26, USED, dots, frame, left_over, np, page

from chb.figlib import figure

T, Y = T26[EARLY], np.log(END - P26[EARLY])
R2 = 1 - float((NOTE4.r ** 2).sum()) / float(((Y - Y.mean()) ** 2).sum())
assert f"{R2:.4f}" == "0.9994" and "".join("+" if r > 0 else "-" for r in NOTE4.r) == "+++------+++"


@figure("p4-03-error-r-squared", size=(FULL, 2.3), kind="graph",
        alt="Left, the logarithm of the pressure that is still missing, twelve dots on a line that falls from 5.5 to 4.0. Right, the residuals: three plus, "
            "six minus, three plus, a clear bow of 0.02 to each side.")
def bow(c):
    page(c, FULL, 2.3)
    f = frame(c, (0, 20), (3.8, 5.8), (0.95, 0.95, 5.6, 5.1))
    f.axes("t", "\\ln\\,(P_\\infty-P)", "min", "", xticks=(0, 5, 10, 15, 20), yticks=(4, 4.5, 5, 5.5), over=0.2)
    c.segment(f(0, NOTE4.a), f(19.5, NOTE4.a + 19.5 * NOTE4.b), color=BACK, width=1.1)
    dots(c, f, T, Y, r=1.8)
    c.label(f(12.2, 5.25), "r^2 = 0.9994", pos="center")
    g = frame(c, (0, 20), (-0.03, 0.03), (8.4, 0.95, 12.4, 5.1))
    g.axes("t", "", "min", "", xticks=(0, 5, 10, 15, 20), yticks=(-0.02, 0, 0.02), yticklabels=("-0.02", "0", "0.02"), over=0.2)
    left_over(c, g, T, NOTE4.r, color=USED, r=1.8)
    c.text((8.6, 5.35), "left over", pos="right", gap=0, color="muted")
