"""P2, Chapter 11, fig:ele-nernst-line. The voltage against the logarithm of the reaction quotient, near and far."""

from _p2_11_nernst import ESTD, LOGK, volts

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("p2-11-nernst-line", size=(FULL, 2.9), kind="graph",
        alt="Two graphs of the voltage of the zinc and copper cell against the logarithm of the reaction quotient, "
            "computed. Left: from minus 4 to 4 the line falls gently from 1.22 to 0.98 volts; the point at zero is the "
            "standard cell with 1.10 volts and the point at 2 has 1.04 volts. Right: the same line over the whole way; it "
            "reaches zero volts at 37.2, where the quotient is K.")
def nernst_line(c):
    f = pl.Frame(c, (-4, 4), (0.9, 1.3), box=(0, 0, 6.4, 4.2))
    f.axes(r"\log Q_\mathrm{r}", "E", "", "V", xticks=range(-4, 5, 2), yticks=(0.9, 1.0, 1.1, 1.2, 1.3),
           yticklabels=("0.9", "1.0", "1.1", "1.2", "1.3"))
    f.curve(volts, -4, 4, color="ink", width=1.8)
    c.point(f(0, ESTD), r=2.4)
    c.text(f(0.1, 1.135), "1 mol/L of each", pos="right", gap=0)
    c.point(f(2, volts(2)), r=2.4)
    c.text(f(1.9, 1.0), "100 times more", pos="left", gap=0)
    c.text(f(1.9, 0.965), "Zn$^{2+}$ than Cu$^{2+}$", pos="left", gap=0)
    c.text(f(0.6, 1.24), "$-29.6$ mV for each factor of ten", pos="center")
    g = pl.Frame(c, (0, 40), (0, 1.2), box=(8.6, 0, 15.0, 4.2))
    g.axes(r"\log Q_\mathrm{r}", "E", "", "V", xticks=range(0, 41, 10), yticks=(0, 0.4, 0.8, 1.2),
           yticklabels=("0", "0.4", "0.8", "1.2"))
    g.curve(volts, 0, LOGK, color="ink", width=1.8)
    c.point(g(LOGK, 0), r=2.8)
    c.text(g(31, 0.63), "flat:", pos="right", gap=0)
    c.text(g(31, 0.5), "$Q_\\mathrm{r} = K$", pos="right", gap=0)
    c.path([g(0, 0.98), g(4, 0.98), g(4, 1.2), g(0, 1.2)], closed=True, color="muted", width=0.7, dash="dashed")
    c.text(g(5, 1.12), "the part on the left", pos="right", gap=0)
