"""P7, Chapter 3, fig:com-charges-two-and-three. The activity coefficient of ions with one, two and three charges."""

from _p7 import STRUT, page
from _p7_03 import gamma, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

XS = [0.3162278 * k / 120 for k in range(1, 121)]


@figure("p7-03-charges-two-and-three", size=(FULL, 2.75), kind="graph",
        alt="A graph against the root of the ionic strength, from 0 to 0.32. Full curves for one, two and three charges fall from 1 to 0.69, 0.23 and "
            "0.035. The dashed curves with a size of 0.50 nm stay above them and end at 0.78, 0.38 and 0.11.")
def charges(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 0.32), (0, 1), box=(1.5, 1.35, 10.6, 5.9))
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2, 0.3), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.15)
    names(c, f, r"$\sqrt{I_m}$, with $I_m$ in mol/kg", "activity coefficient", down=0.85, up=0.25)
    for z, words in ((1, "one charge"), (2, "two charges"), (3, "three charges")):
        f.curve(([0, *XS], [1] + [gamma(x * x, 0, z) for x in XS]), width=1.5)
        f.curve(([0, *XS], [1] + [gamma(x * x, 0.5, z) for x in XS]), color="ink", dash="dashed", width=1.0)
        end = 0.5 * (gamma(0.1, 0, z) + gamma(0.1, 0.5, z))
        c.text(f(0.327, end), STRUT + words, pos="right", gap=2)
