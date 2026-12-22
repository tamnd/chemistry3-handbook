"""P1, Chapter 3, fig:lim-half-gram-more. The gas that 0.50 g more of the acid brings, in each of the five glasses."""

from _p1_03 import ACIDS, CO2, bar, gas

from chb.figlib import figure, tint

MORE = 0.50
NEW = [gas(a + MORE) - gas(a) for a in ACIDS]
assert [round(n, 2) for n in NEW] == [0.34, 0.34, 0.02, 0, 0]

ALT = ("Five bars, one for each glass. White is the gas that has left already: 0.34, 0.69, 1.03, 1.05 and 1.05 g. On "
       "top, filled, is the new gas from 0.50 g more acid: 0.34 g in glass 1 and in glass 2, 0.02 g in glass 3, and "
       "nothing in glasses 4 and 5.")


@figure("p1-03-half-gram-more", size=(4.6, 2.2), alt=ALT, kind="graph")
def half_gram_more(c):
    k, step, w = 3.2, 2.3, 1.3
    c.segment((-0.3, 0), (4 * step + w + 0.3, 0), width=0.9)
    for i, (acid, new) in enumerate(zip(ACIDS, NEW, strict=True)):
        x, old = step * i, gas(acid)
        bar(c, x, 0, x + w, k * old, color=CO2, width=0.8, fill="white")
        if new:
            bar(c, x, k * old, x + w, k * (old + new), color=CO2, width=0.8, fill=tint(CO2, 0.4))
        c.text((x + w / 2, k * old / 2), f"{old:.2f} g", size="footnotesize")
        c.text((x + w / 2, k * (old + new) + 0.28), f"+ {new:.2f} g" if new else "+ 0", color=CO2, size="footnotesize")
        c.text((x + w / 2, -0.35), f"glass {i + 1}")
