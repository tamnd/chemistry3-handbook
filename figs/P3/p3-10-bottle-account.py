"""P3, Chapter 10, fig:mix-bottle-account. The chemical potential of carbon dioxide above and in the water, closed and open."""

from _p3 import GIBBS, page
from _p3_10 import WATER, lines, tint

from chb.figlib import FULL, figure

H = 2.9


@figure("p3-10-bottle-account", size=(FULL, H), kind="graph",
        alt="Two accounts of the chemical potential of carbon dioxide, each with a place for the gas and a place for the water. Closed bottle: gas at 3 bar "
            "and water stand at the same level. Open bottle: the water stands where it was, and the gas of the room, 0.0004 bar, stands far below. "
            "An arrow goes down from the water to the gas.")
def account(c):
    page(c, FULL, H)
    for k, title in enumerate(("closed", "open")):
        x0 = 1.0 + 6.4 * k
        c.path([(x0, 0.7), (x0, 6.2)], arrow="->", width=0.9)
        c.text((x0 - 0.05, 6.4), r"$\mu(\mathrm{CO_2})$", pos="above")
        c.text((x0 + 3.1, 6.75), title)
        c.path([(x0 + 3.2, 0.7), (x0 + 5.6, 0.7), (x0 + 5.6, 4.6), (x0 + 3.2, 4.6)], color=None, closed=True, fill=tint(WATER, 0.88))
        low = 4.6 if k == 0 else 2.1
        c.segment((x0 + 0.5, low), (x0 + 2.7, low), color=GIBBS, width=2.2)
        c.segment((x0 + 3.2, 4.6), (x0 + 5.6, 4.6), color=GIBBS, width=2.2)
        lines(c, (x0 + 1.6, low + (0.62 if k == 0 else -0.62)), ("gas above,", ("3 bar", "0.0004 bar")[k]))
        lines(c, (x0 + 4.4, 5.22), ("in the water,", "charged at 3 bar"))
    c.segment((3.7, 4.6), (4.2, 4.6), color=GIBBS, width=0.8, dash="dashed")
    c.text((5.4, 2.6), "equal: rest")
    c.arrow((10.55, 4.45), (9.2, 2.25), color=GIBBS, width=2.0)
    lines(c, (11.8, 2.6), ("not equal:", "the gas leaves"))
