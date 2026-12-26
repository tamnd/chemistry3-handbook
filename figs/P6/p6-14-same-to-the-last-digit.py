"""P6, Chapter 14, fig:top-last-digit. The rate constant of two balls from 100 to 2000 K by both roads."""

from _p6_14 import by_collisions, by_states, curve, FULL, graph, LIGHT, MANY, MARK, page, SMALL, WAY, words

from chb.figlib import figure


@figure("p6-14-same-to-the-last-digit", size=(FULL, 2.8), kind="graph",
        alt="A line that rises like a root from 2.2 at 100 K to 10.0 at 2000 K, in units of ten to the minus 10 cubic centimetres in "
        "a second. Eight open rings lie on it.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.3, 1.35, 12.9, 6.1), (0, 2100), (0, 11), range(0, 2001, 500), (0, 5, 10), "temperature in K",
              "$k_\\mathrm{r}$ in $10^{-10}$ cm$^3$/s")
    curve(c, g, lambda t: 1e10 * by_collisions(*LIGHT, t), 100, 2000, WAY, width=2.2)
    for t in (100, 200, 300, 500, 800, 1200, 1600, 2000):
        a, b = by_collisions(*LIGHT, t), by_states(*LIGHT, t)
        assert abs(a / b - 1) < 1e-12
        c.circle(g(t, 1e10 * b), 0.13, color=MANY, width=1.6, fill="white", layer=MARK)
    words(c, *g(980, 5.6), "line: disc times speed", pos="right", color=WAY)
    words(c, *g(980, 4.5), "rings: $kT/h$ times open states", pos="right", color=MANY)
    words(c, *g(330, 3.2), "$3.86$ at 300 K", pos="right", size=SMALL)
