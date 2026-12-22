"""P2, Chapter 10, fig:sto-six-facts. How the six unknowns of the drop hang on the gas and on h, one fact each."""

from _p2_10 import CARBONATE, MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

GAS, ACID = "#E4E7EA", tint(MARK, 0.75)
TOP = ((5.0, "CO2", GAS), (11.0, "HCO3-", tint(CARBONATE, 0.35)), (17.0, "CO3^2-", tint(CARBONATE, 0.7)),
       (23.0, "Ca^2+", tint(el.colour("Ca"), 0.6)))
CHARGE = {"Ca^2+": 2, "H3O+": 1, "HCO3-": -1, "CO3^2-": -2, "OH-": -1}
W, H = 2.6, 1.3


def plate(c, x, y, words, fill, w=W):
    c.path([(x - w / 2, y - H / 2), (x + w / 2, y - H / 2), (x + w / 2, y + H / 2), (x - w / 2, y + H / 2)], closed=True,
           color="ink", width=0.7, fill=fill)
    c.text((x, y), words)


@figure("p2-10-six-facts", size=(FULL, 3.0), kind="drawing",
        alt="A chain of boxes. The pressure of the gas leads by fact 1 to carbon dioxide, by fact 2 to hydrogencarbonate, by "
            "fact 3 to carbonate and by fact 4 to calcium. The unknown h enters at facts 2 and 3, and leads by fact 5 to "
            "hydroxide. Below, fact 6 sets twice calcium and h equal to hydrogencarbonate, twice carbonate and hydroxide.")
def six_facts(c):
    y, low = 8.6, 5.0
    c.text((0.9, y), "$p$")
    c.arrow((1.4, y), (TOP[0][0] - W / 2, y), color="muted", width=1.2)
    for k, (x, name, fill) in enumerate(TOP):
        plate(c, x, y, "$" + ch.tex(name) + "$", fill)
        if k:
            c.arrow((TOP[k - 1][0] + W / 2, y), (x - W / 2, y), color="muted", width=1.2)
        c.text(((x + TOP[k - 1][0]) / 2 if k else 2.6, y + 0.7), str(k + 1), color=MARK)
    c.text((23.0, y + 1.3), "the stone")
    c.text((0.9, y + 1.3), "the gas")
    plate(c, 11.0, low, "$h$", ACID, 2.0)
    plate(c, 17.0, low, "$" + ch.tex("OH-") + "$", tint("#6A3FA0", 0.72))
    c.arrow((12.0, low), (17.0 - W / 2, low), color="muted", width=1.2)
    c.text((13.9, low + 0.7), "5", color=MARK)
    c.arrow((10.2, low + H / 2), (8.0, y - 0.15), color=MARK, width=1.2)
    c.arrow((11.8, low + H / 2), (14.0, y - 0.15), color=MARK, width=1.2)
    c.text((5.8, low), "the one unknown", pos="center", gap=0)
    c.segment((0.2, 3.3), (26.6, 3.3), color="muted", width=0.7)
    assert sum(q for q in CHARGE.values() if q > 0) == 3 and sum(q for q in CHARGE.values() if q < 0) == -4
    c.text((0.6, 1.6), "6", color=MARK)
    plate(c, 5.4, 1.6, "$2\\,[" + ch.tex("Ca^2+") + "]$", TOP[3][2], 4.0)
    c.text((7.95, 1.6), "+")
    plate(c, 9.4, 1.6, "$h$", ACID, 1.8)
    c.text((11.4, 1.6), "=")
    plate(c, 13.9, 1.6, "$[" + ch.tex("HCO3-") + "]$", TOP[1][2], 3.8)
    c.text((16.35, 1.6), "+")
    plate(c, 19.0, 1.6, "$2\\,[" + ch.tex("CO3^2-") + "]$", TOP[2][2], 4.1)
    c.text((21.6, 1.6), "+")
    plate(c, 24.1, 1.6, "$[" + ch.tex("OH-") + "]$", tint("#6A3FA0", 0.72), 3.4)
    c.text((7.0, 0.2), "all plus charge")
    c.text((19.0, 0.2), "all minus charge")
