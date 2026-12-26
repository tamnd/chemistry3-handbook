"""O3, Chapter 4, fig:sup-gas-ladder. Seven acids on the ladder of the gas."""

from _o3_04 import GREY, IN, OUT, gas, ladder, page, show, upright, words

from chb.figlib import FULL, figure

H = 3.3
INK = {"methanol": IN, "ethanol": GREY, "tert-butanol": OUT}


@figure("o3-04-gas-ladder", size=(FULL, H), kind="graph",
        alt="An upright ladder from 1400 to 1620 kJ/mol. From the bottom: benzoic acid 1423, acetic acid 1457, phenol 1462, tert-butanol 1568, ethanol 1587, methanol 1597, "
            "toluene 1600.")
def rungs(c):
    page(c, FULL, H)
    at = upright(c, 3.0, 0.45, 7.3, 1400, 1620, range(1400, 1621, 40), r"$\Delta H_\mathrm{acid}$ in kJ/mol")
    acids = ("benzoic acid", "acetic acid", "phenol", "tert-butanol", "ethanol", "methanol", "toluene")
    ladder(c, 4.2, 6.4, at, [(show(a), gas(a)[0], INK.get(a, "ink")) for a in acids], value=lambda v: f"{v:.0f}", least=0.46)
    words(c, 8.9, 0.75, "gives its proton most easily", "mutedtext", "right")
    c.arrow((8.75, 0.75), (8.2, 0.95), color=GREY, width=0.8)
