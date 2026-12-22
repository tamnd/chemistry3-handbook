"""P2, Chapter 4, fig:why-n2o4-turn. The Gibbs energy of N2O4 that splits, with the two gases on their sides."""

from _p2_04 import SPLIT, gibbs, turn

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import chem as ch
from chb.figlib import physics as pl

BROWN = "#9A3412"
ch.conserved({"N2O4": 1}, {"NO2": 2})


@figure("p2-04-n2o4-turn", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The Gibbs energy of N2O4 that splits into two NO2, against the temperature from 250 to 400 kelvin. The line falls "
            "from plus 13 to minus 13 kilojoules and crosses zero at 325 kelvin. At 298 kelvin it is plus 4.78. The left side "
            "is pale and has the name N2O4, the right side is brown and has the name 2 NO2.")
def n2o4_turn(c):
    pl.plot_frame(c, 250, 400, -15, 15, x="T", y="\\Delta G^\\circ", xunit="K", yunit="kJ/mol", xticks=(250, 273, 298, 325, 373, 400), yticks=(-10, 0, 10))
    t = turn(SPLIT)
    n = 50
    for k in range(n):
        a = 250 + 150 * k / n
        c.polygon([(a, -15), (400, -15), (400, 15), (a, 15)], fill=tint(BROWN, 0.97 - 0.45 * k / n), color=None, layer=BACK)
    c.segment((250, 0), (400, 0), width=0.8)
    c.segment((250, gibbs(SPLIT, 250)[2]), (400, gibbs(SPLIT, 400)[2]), color="accent", width=1.6)
    c.point((t, 0), r=2.6)
    c.text((t, 0), "325 K", pos="above right", gap=3)
    c.point((298.15, gibbs(SPLIT)[2]), r=2.2)
    c.text((298.15, gibbs(SPLIT)[2]), "+4.78", pos="above right", gap=3)
    c.label((270, -7), r"\mathrm{N_2O_4}", pos="center")
    c.label((380, 7), r"\mathrm{2\,NO_2}", pos="center")
