"""P2, Chapter 13, fig:sea-summary-three-views. One more bit of gas goes into the glass: what you see, the particles, the symbols."""

from _p2_13 import BICARB, CARB, GAS, constants, shares, shell, tint, tumbler, under_air

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

K = constants(25.75, 35.0)


def water(uatm):
    ph, total = under_air(2304.7e-6, uatm * 1e-6, K)
    return ph, total * shares(ph, K)[2]


(P0, Y0), (P1, Y1) = water(404.7), water(404.7 * 1.01)
assert round(100 * (Y1 / Y0 - 1), 1) == -0.6 and round(P1 - P0, 4) == -0.0035
ch.conserved({"CO2": 1, "CO3^2-": 1, "H2O": 1}, {"HCO3-": 2})
LOOK = {"CO2": GAS, "CO3^2-": CARB, "HCO3-": BICARB}


@figure("p2-13-summary-three-views", size=(FULL, 2.45), panels=3, kind="three-views",
        alt="Three panels. What you see: a glass of sea water with a shell, and an arrow of carbon dioxide into it; nothing "
            "changes. What the particles do: a carbon dioxide and a carbonate ion become two hydrogencarbonate ions. What the symbols say: the "
            "reaction; the gas up by 1 percent, carbonate and Omega down by 0.6 percent, the pH down by 0.0035.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    tumbler(see, 5, 0.4, w=6.0, h=7.2, level=0.78)
    shell(see, 5, 0.7, 2.4)
    see.label((5, 9.0), ch.tex("CO2"), pos="center", color=GAS)
    see.arrow((5, 8.4), (5, 6.7), color=GAS, width=1.4)

    def particle(x, y, s):
        do.circle((x, y), 1.28, n=40, color=LOOK[s], width=0.9, fill=tint(LOOK[s], 0.78))
        do.label((x, y), ch.tex(s), pos="center", size="tiny")
    for x, y, s in ((3.3, 8.1, "CO2"), (6.7, 8.1, "CO3^2-"), (3.3, 2.7, "HCO3-"), (6.7, 2.7, "HCO3-"), (1.6, 5.4, "HCO3-"), (8.4, 5.4, "HCO3-")):
        particle(x, y, s)
    do.arrow((5, 6.5), (5, 4.1), width=1.3)

    symbols.label((5, 8.7), ch.terms({"CO2": 1, "CO3^2-": 1}), pos="center")
    symbols.label((5, 7.5), r"+\,\mathrm{H_2O} \rightleftharpoons " + ch.terms({"HCO3-": 2}), pos="center")
    for y, name, change, colour in ((5.4, ch.tex("CO2"), r"+1\,\%", GAS), (4.0, ch.tex("CO3^2-"), r"-0.6\,\%", CARB),
                                    (2.6, r"\Omega", r"-0.6\,\%", CARB), (1.2, r"\mathrm{pH}", r"-0.0035", "ink")):
        symbols.label((3.2, y), name, pos="center", color=colour)
        symbols.label((6.8, y), change, pos="center", color=colour)
