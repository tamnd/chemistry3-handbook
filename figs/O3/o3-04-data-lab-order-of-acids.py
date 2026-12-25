"""O3, Chapter 4, fig:sup-lab-order. The ten acids of the lab in the three orders, from data/O3/three-scales."""

from _o3_04 import DMSO, GAS, GREY, IN, OUT, RICH, WATER, gas, page, pka, show, tint, words

from chb.figlib import FULL, figure

H = 3.3
TEN = ("acetic acid", "benzenethiol", "benzoic acid", "tert-butanol", "cyclopentadiene", "methanol", "phenol", "toluene", "trifluoroethanol", "water")
MOVERS = {"benzenethiol": OUT, "tert-butanol": IN, "water": RICH}


@figure("o3-04-data-lab-order-of-acids", size=(FULL, H), kind="graph",
        alt="Three columns of ten acids with the best acid on top and lines between equal names. Benzenethiol goes from place 3 in water to 1 in DMSO. Water goes from place 6 in "
            "water to 10 in the gas. tert-Butanol goes from place 9 in both liquids to 7 in the gas. Toluene is last in the liquids and ninth in the gas.")
def orders(c):
    page(c, FULL, H)
    # equal numbers get a sign: phenol and cyclopentadiene in DMSO; benzoic acid and benzenethiol in the gas, whose errors overlap
    columns = ((1.9, "in water", WATER, pka), (6.73, "in DMSO", DMSO, lambda a: pka(a, "dmso")), (11.55, "in the gas", GAS, lambda a: gas(a)[0]))
    y = lambda n: 7.1 - 0.7 * n
    places = []
    for x, t, ink, value in columns:
        words(c, x, 7.95, t, ink)
        order = sorted(TEN, key=lambda a, value=value: (value(a), pka(a)))
        places.append({a: n for n, a in enumerate(order)})
        for n, a in enumerate(order):
            words(c, x, y(n), show(a), MOVERS.get(a, "ink"))
    for k in (0, 1):
        for a in TEN:
            ink = MOVERS.get(a)
            c.segment((columns[k][0] + 1.55, y(places[k][a])), (columns[k + 1][0] - 1.55, y(places[k + 1][a])), color=ink or tint(GREY, 0.45), width=1.4 if ink else 0.7)
    for x, n in ((6.73, places[1]["phenol"]), (11.55, places[2]["benzoic acid"])):
        c.path([(x + 1.42, y(n) + 0.15), (x + 1.52, y(n)), (x + 1.52, y(n + 1)), (x + 1.42, y(n + 1) - 0.15)], color="ink", width=0.9) if x > 7 else \
            c.path([(x - 1.42, y(n) + 0.15), (x - 1.52, y(n)), (x - 1.52, y(n + 1)), (x - 1.42, y(n + 1) - 0.15)], color="ink", width=0.9)
