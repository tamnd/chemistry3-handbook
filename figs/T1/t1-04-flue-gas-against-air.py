"""T1, Chapter 4, Section 4. fig:rxb-flue-gas-against-air. The dry chimney gas of methane against the excess air."""

from _t1 import GREY, SUGAR, page, tint, words
from _t1_04 import COAL
from _t1_numbers import FLUE, flue

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

H = 3.3
assert round(100 * flue(0)[1], 1) == 11.7 and round(100 * flue(0.2)[0], 1) == 3.8 and FLUE[4] == 21.1


@figure("t1-04-flue-gas-against-air", size=(FULL, H), kind="graph",
        alt="Percent of the dry gas against the excess air from minus 20 to 100 percent. The curve of oxygen begins at zero for no excess and rises to 11. The curve of carbon dioxide begins at 11.7 and falls to 5.5. A dashed line goes from 4 percent on the axis to the curve of oxygen and down to 21 percent of excess. The region left of zero, with too little air, is grey and has the words carbon monoxide.")
def way(c):
    page(c, FULL, H)
    f = ph.Frame(c, (-20, 100), (0, 14), box=(1.5, 1.2, 10.6, 7.4))
    f.axes("e", r"\text{share of the dry gas}", r"\%", r"\%", xticks=range(-20, 101, 20), yticks=range(0, 15, 2))
    c.path([f(-20, 0), f(0, 0), f(0, 14), f(-20, 14)], closed=True, color=GREY, width=0.6, fill=tint(GREY, 0.75), layer=BACK)
    words(c, *f(-10, 7), ["too little", "air:", "carbon", "monoxide"], size="small")
    es = [k / 50 for k in range(51)]
    for j, colour in ((0, SUGAR), (1, COAL)):
        c.path([f(100 * e, 100 * flue(e)[j]) for e in es], color=colour, width=2.0, dash="solid" if j == 0 else "dashed")
    words(c, *f(101, 100 * flue(1)[0]), "oxygen", pos="right", colour=SUGAR)
    words(c, *f(101, 100 * flue(1)[1]), ["carbon", "dioxide"], pos="right", colour=COAL)
    x = FLUE[4]
    c.path([f(0, 4), f(x, 4), f(x, 0)], color=GREY, width=1.0, dash="dashed", arrow="->")
    c.point(f(x, 4), color=SUGAR, r=2.6)
    words(c, *f(x + 2, 1.6), r"21\,\% excess", pos="right")
