"""P1, Chapter 8, fig:pul-two-scales. The electronegativities of Allen against those of Pauling, main groups."""

from _p1_08 import LEFT, PUSH
from _p1_08_chi import ALLEN, PAULING

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

BOTH = [s for s in PAULING if s in ALLEN]
FAR = [s for s in BOTH if abs(ALLEN[s] - PAULING[s]) >= 0.25]


@figure("p1-08-two-scales", size=(WIDE, 3.6), kind="graph",
        alt="Each point is one element of the main groups. To the right its electronegativity on the scale of Pauling, upwards on "
            "the scale of Allen. Nearly all points lie close to the dashed line of equal values. Chlorine, bromine and iodine "
            "lie a little below the line, and lead lies far below it.")
def two_scales(c):
    assert FAR == ["Cl", "Br", "I", "Pb"] and round(ALLEN["Cl"] - PAULING["Cl"], 2) == -0.29
    f = ph.Frame(c, (0, 4.4), (0, 4.4), box=(0, 0, 7.4, 5.4))
    f.axes(r"\text{Pauling}", r"\text{Allen}", "", "", xticks=range(5), yticks=range(5), grid=False)
    f.curve(((0, 4.3), (0, 4.3)), color="muted", width=0.8, dash="dashed")
    for s in BOTH:
        c.point(f(PAULING[s], ALLEN[s]), color=PUSH if s in FAR else LEFT, r=2.0)
    for s, pos in (("F", "above left"), ("O", "above left"), ("N", "above left"), ("H", "above left"), ("Na", "below right"),
                   ("Cl", "below right"), ("Br", "below right"), ("I", "below right"), ("Pb", "below right")):
        c.label(f(PAULING[s], ALLEN[s]), rf"\mathrm{{{s}}}", pos=pos, gap=2, color=PUSH if s in FAR else LEFT)
