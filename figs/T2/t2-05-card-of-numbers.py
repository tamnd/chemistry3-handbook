"""T2, Chapter 5, fig:cnv-card-of-numbers. Six pure numbers, each with a sentence and a value."""

from _t2 import HEAT, MOLECULES, MOMENTUM, WATER, words
from _t2_05 import D_SUGAR, F_PIPE, NU, NU_PIPE, PR, RE_PIPE, nusselt, page, tint

from chb.figlib import FULL, figure

SC = NU / D_SUGAR
assert (round(PR["water"], 1), round(SC, -2), round(NU_PIPE["water"]), round(nusselt(RE_PIPE, SC), -1), round(F_PIPE, 3)) == (7.0, 1900, 121, 790, 0.027)
CARDS = ((r"$\mathrm{Re}$", "20,000", ["Viscosity is 20,000 times", "slower than the stream."], WATER),
         (r"$\mathrm{Pr}$", "7.0", ["Push spreads 7 times", "faster than heat."], HEAT),
         (r"$\mathrm{Sc}$", "1900", ["Push spreads 1900 times", "faster than sugar."], MOLECULES),
         (r"$\mathrm{Nu}$", "121", ["The pipe is as wide as", "121 films for heat."], HEAT),
         (r"$\mathrm{Sh}$", "790", ["The pipe is as wide as", "790 films for sugar."], MOLECULES),
         (r"$f$", "0.027", [r"\strut Friction is 0.027 times", r"$\tfrac18\rho\bar u^2$, a push for each area."], MOMENTUM))


@figure("t2-05-card-of-numbers", size=(FULL, 2.8), kind="story",
        alt="Six cards in two rows with the signs Re, Pr, Sc, Nu, Sh and f, a value on each card and one sentence below it.")
def views(c):
    page(c, FULL, 2.8)
    for i, (sign, value, says_, ink) in enumerate(CARDS):
        x, y = 0.25 + 4.4 * (i % 3), 3.75 - 3.5 * (i // 3)
        c.rounded_rect(x, y, x + 4.15, y + 3.1, 0.18, color=ink, width=1.3, fill=tint(ink, 0.93))
        c.rounded_rect(x + 0.2, y + 1.95, x + 1.35, y + 2.85, 0.12, color=ink, width=0.8, fill=tint(ink, 0.72))
        c.text((x + 0.775, y + 2.4), sign, pos="center", size="large")
        c.text((x + 2.7, y + 2.4), r"\strut " + value, pos="center", size="large")
        words(c, x + 2.075, y + 0.95, says_, line=0.45)
