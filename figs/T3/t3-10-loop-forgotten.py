"""T3, Chapter 10, fig:lca-forgotten. The climate sum with the loop and without it."""

from _t3 import ENERGY, GREY, MASS, page, says, words
from _t3_10 import CLIMATE_LOOP, KWH, LOOP, STEEL, Paper, bar

from chb.figlib import figure


@figure("t3-10-loop-forgotten", size=(5.3, 2.4), kind="graph", aspect="auto",
        alt="Two bars. Without the loop 2.50 kilograms: 1.60 from electricity, 0.80 from steel, 0.10 from the workshop. With the loop 3.26 kilograms: 2.27, 0.89 and 0.10. The difference is 0.76.")
def fig(c):
    page(c, 5.3, 2.4)
    k, x0 = 2.55, 3.4
    ce, cs, cw = CLIMATE_LOOP
    for y, name, e, s in ((4.1, "without the loop", KWH, STEEL), (2.2, "with the loop", *LOOP)):
        words(c, x0 - 0.2, y + 0.4, name, pos="left")
        x = x0
        for v, ink, hatch, t in ((e * ce, ENERGY, False, "electricity"), (s * cs, MASS, True, "steel"), (cw, GREY, False, "")):
            bar(c, x, y, v * k, 0.8, ink, hatch=hatch)
            if t:
                words(c, x + v * k / 2, y + 1.08, f"{t} {v:.2f}")
            x += v * k
        words(c, x + 0.12, y + 0.4, f"{e * ce + s * cs + cw:.2f} kg", pos="right")
    words(c, 3.4, 1.4, "The last small piece is the workshop itself, 0.10 kg.", pos="right", colour="mutedtext")
    says(c, 13.2, 0.45, "computed with our round numbers")
