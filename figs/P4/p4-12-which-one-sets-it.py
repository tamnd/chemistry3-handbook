"""P4, Chapter 12, fig:cro-which-one. The whole constant against the constant of the act in water at 25 °C."""

from _p4_12 import ACT, FULL, KD, WAY, frame, math, page, tens, whole

from chb.figlib import figure


@figure("p4-12-which-one-sets-it", size=(FULL, 2.8), kind="graph",
        alt="A dark curve on two axes with powers of ten. On the left it climbs along a dashed violet line, the act. Near 7 times ten to the ninth it bends, "
            "and on the right it runs along a dashed teal line, the limit. A dot marks the middle of the bend, at half of the limit.")
def which(c):
    page(c, FULL, 2.8)
    f = frame(c, (7, 12), (7, 11), (1.7, 1.1, 12.7, 6.3))
    x, xl = tens(7, 12)
    y, yl = tens(7, 11)
    f.axes(r"k_\mathrm{act}", "k", r"L/(mol\,s)", r"L/(mol\,s)", xticks=x, xticklabels=xl, yticks=y, yticklabels=yl)
    lim = math.log10(KD)
    f.curve(((7, 11), (7, 11)), color=ACT, width=1.3, dash="dashed")
    f.curve(((7, 12), (lim, lim)), color=WAY, width=1.3, dash="dashed")
    f.curve(lambda u: math.log10(whole(10**u)), 7, 12, color="ink", width=2.2)
    f.point(lim, math.log10(KD / 2), color="ink", r=2.6)
    assert abs(whole(KD) - KD / 2) < 1
    c.text(tuple(f(8.95, 8.45)), "the act sets the rate", pos="right", gap=0, color=ACT)
    c.text(tuple(f(12, lim)), "the way sets the rate", pos="above left", gap=5, color=WAY)
    c.text(tuple(f(lim, math.log10(KD / 2)) + (0.2, -0.3)), "half and half", pos="right", gap=0)
