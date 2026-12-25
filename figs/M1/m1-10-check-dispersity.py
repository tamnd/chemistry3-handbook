"""M1, Chapter 10: check dispersity."""

from _m1_10 import ONE, chance, graph, page, pairs, poisson, words

from chb.figlib import FULL, figure


H = 2.0


@figure("m1-10-check-dispersity", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three graphs of the number of chains against the length from 0 to 150 units. Left: a broad hill with its top near 25. Middle: a slope that falls from the first unit on. "
            "Right: a narrow hill round 50.")
def three_samples(c):
    page(c, FULL, H)
    for k, share in enumerate((pairs, chance, poisson)):
        x0 = 0.7 + 4.4 * k
        top = max(share(j, 50) for j in range(1, 150))
        f = graph(c, (0, 150), (0, 1.12), (x0, 1.2, x0 + 3.6, 4.3), (0, 50, 100, 150), (), "length in units" if k == 1 else "", "chains" if k == 0 else "", up=0.12)
        c.path([f(j, share(j, 50) / top) for j in range(1, 151)], color=ONE, width=1.8)
        words(c, x0 + 3.3, 3.85, str(k + 1), "mutedtext")
