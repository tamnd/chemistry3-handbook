"""O3, Chapter 4, fig:sup-opening. Three alcohols on the ladder of water and on the ladder of the gas."""

from _o3_04 import GREY, IN, OUT, gas, ladder, page, pka, show, tint, upright, words

from chb.figlib import FULL, figure

INK = {"methanol": IN, "ethanol": GREY, "tert-butanol": OUT}
FORMULA = {"methanol": r"$\mathrm{CH_3OH}$", "ethanol": r"$\mathrm{CH_3CH_2OH}$", "tert-butanol": r"$\mathrm{(CH_3)_3COH}$"}


@figure("o3-04-opening-ladder-upside-down", size=(FULL, 2.7), kind="graph",
        alt="Two upright ladders with the best acid at the bottom. In water, from the bottom: methanol 15.5, ethanol 15.9, tert-butanol 19.2. In the gas, from the "
            "bottom: tert-butanol 1568, ethanol 1587, methanol 1597 kJ/mol. The lines from rung to rung cross.")
def ladders(c):
    page(c, FULL, 2.7)
    left = upright(c, 1.0, 0.7, 5.6, 15, 20, range(15, 21), r"$\mathrm{p}K_\mathrm{a}$ in water")
    right = upright(c, 12.4, 0.7, 5.6, 1560, 1600, (), "")
    for v in range(1560, 1601, 10):
        c.segment((12.4, right(v)), (12.5, right(v)), color="ink", width=0.8)
        words(c, 12.6, right(v), f"${v}$", "mutedtext", "right")
    words(c, 11.7, 6.15, r"$\Delta H_\mathrm{acid}$ in the gas, kJ/mol")
    names = list(INK)
    ladder(c, 4.35, 5.45, left, [(f"{show(n)}  {pka(n):.1f}", pka(n), INK[n]) for n in names], side="left")
    ladder(c, 8.0, 9.1, right, [(f"{gas(n)[0]:.0f}  {show(n)}", gas(n)[0], INK[n]) for n in names], side="right")
    for n in names:
        c.segment((5.5, left(pka(n))), (7.95, right(gas(n)[0])), color=tint(INK[n], 0.35), width=1.0, dash="dashed")
    words(c, 6.72, 0.25, "the best acid stands at the bottom", "mutedtext")
