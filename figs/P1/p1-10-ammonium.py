"""P1, Chapter 10, fig:lew-ammonium. A lone pair of ammonia becomes a shared pair with a proton."""

from _p1_10 import AMMONIA, AMMONIUM, MARK, OUTER, Dots, draw

from chb.figlib import FULL, figure

PROTON = Dots([("H", 0, 0)])
assert PROTON.charges == [1] and AMMONIA.electrons == AMMONIUM.electrons == 8


@figure("p1-10-ammonium", size=(FULL, 1.95), kind="structure",
        alt="Ammonia, with one lone pair on N, and a hydrogen ion with no electron. A curved arrow goes from the lone pair to "
            "the hydrogen ion. After it the ammonium ion: N with four lines to four H, and a plus sign beside N.")
def ammonium(c):
    c.fixed = 1.0
    at = draw(c, AMMONIA, (1.4, 0), light=(0,))
    c.text((3.15, 0.0), "+", pos="center")
    h = draw(c, PROTON, (3.95, 0.0), angles={0: [45]})
    p, q = at[0] + (0.06, 0.34), h[0] + (-0.1, 0.24)
    n = 30
    c.path([(1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * (p + (0.25, 0.85)) + 3 * (1 - t) * t ** 2 * (q + (-0.35, 0.9)) + t ** 3 * q
            for t in (k / n for k in range(n + 1))], color=MARK, width=1.3, arrow="->")
    c.arrow((5.0, 0), (6.0, 0), width=1.4)
    draw(c, AMMONIUM, (7.6, 0), light=(0,), angles={0: [45]})
    v = OUTER["N"]
    for x, d in ((1.4, AMMONIA), (7.6, AMMONIUM)):
        c.text((x, -1.55), f"N counts {d.lone[0]} + {d.order(0)} = {v - d.charge(0)} of {v}", pos="center", color=MARK)
