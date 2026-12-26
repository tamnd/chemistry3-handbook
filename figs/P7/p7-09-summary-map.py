"""P7, Chapter 9, fig:way-summary-map. From three ways to one ceiling."""

from _p7 import GREY, page
from _p7_09 import GOOD, PARTNER
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-09-summary-map", size=(FULL, 3.6), kind="drawing",
        alt="A map. At the top three ways to the metal: walk, pull, flow. The pull is taken away by much extra salt. From the walk an arrow goes down to the rule of the mean and the two laws of Fick. From there two "
            "arrows: with liquid at rest to Cottrell's law, the layer grows and the current falls with the root; with moving liquid to the limiting current, the layer stays. "
            "The flow also points to the limiting current.")
def summary(c):
    page(c, FULL, 3.6)
    a = box(c, 4.2, 8.3, 2.6, 0.9, "it walks", PARTNER)
    b = box(c, 1.45, 8.3, 2.1, 0.9, "it is pulled", GREY)
    d = box(c, 11.0, 8.3, 2.6, 0.9, "it flows", PARTNER)
    e = box(c, 1.45, 5.75, 2.4, 1.3, ["gone, with", "much salt"], GREY)
    link(c, b, e)
    m = box(c, 5.6, 5.75, 4.6, 1.3, ["each box: mean of neighbours", "two laws of Fick"], PARTNER)
    link(c, a, m)
    p = box(c, 3.0, 2.3, 5.3, 1.75, ["the layer grows", r"$j = zFc^*\sqrt{D/\pi t}$"], GOOD, strong=True, line=0.8)
    q = box(c, 10.2, 2.3, 5.3, 1.75, ["the layer stays", r"$j_\mathrm{lim} = zFDc^*/\delta$"], GOOD, strong=True, line=0.8)
    link(c, m, p, "liquid at rest", side=-1, at=0.5)
    link(c, m, q)
    link(c, d, q, "sets an end", side=1, at=0.35)
    c.text((3.0, 0.75), r"\strut current falls with the root", color="mutedtext")
    c.text((10.2, 0.75), r"\strut no voltage helps", color="mutedtext")
