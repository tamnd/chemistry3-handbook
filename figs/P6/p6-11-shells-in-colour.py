"""P6, Chapter 11, fig:rdf-shells. One atom of the model of argon at 100 K with one, two and three shells (simulated)."""

from _p6_11 import ATOMS, ENERGY, FILL, FULL, MANY, SIDE, STORE, WAY, hypot, page, tint, words

from chb.figlib import figure


@figure("p6-11-shells-in-colour", size=(FULL, 2.5), kind="particles",
        alt="Three pictures of one red ball with its neighbours. Left: twelve blue balls around it; those before the red one "
            "are only rings. Middle: behind them come brown balls. Right: behind these again come grey balls. The balls stand "
            "in no rows.")
def fig(c):
    page(c, FULL, 2.5)
    p, side = ATOMS["liquid-100"], SIDE["liquid-100"]
    a = p[393]
    near = [tuple(v - w - side * round((v - w) / side) for v, w in zip(b, a)) for j, b in enumerate(p) if j != 393]
    near = [(1 + (hypot(*q) >= 0.535) + (hypot(*q) >= 0.875), q) for q in near if hypot(*q) < 1.2]
    assert [sum(n == m for n, _ in near) for m in (1, 2, 3)] == [12, 43, 92]
    k, hues = 1.62, {0: ENERGY, 1: WAY, 2: MANY, 3: STORE}
    for shells, x0, name in ((1, 2.1, "12 atoms"), (2, 6.4, "and 43"), (3, 10.95, "and 92")):
        seen = [(0, (0, 0, 0))] + [(n, q) for n, q in near if n <= shells and (n == 1 or q[2] < 0)]
        for z, (n, q) in enumerate(sorted(seen, key=lambda s: s[1][2])):
            x, y = x0 + k * q[0], 3.6 + k * q[1]
            c.circle((x, y), 0.17 * k, color=hues[n], width=0.8, fill=None if n == 1 and q[2] > 0 else tint(hues[n], 0.3 if n < 2 else 0.6), layer=FILL + z / 1000)
        words(c, x0, 0.75, name)
