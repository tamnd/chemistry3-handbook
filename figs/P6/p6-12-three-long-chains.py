"""P6, Chapter 12, fig:ups-chains. The still picture of the moving figure: three chains of 1000 links in space."""

from _p6_12 import FACTOR, FULL, MANY, MARK, SMALL, WAY, chain_in_space, mean, page, place3, sqrt, start, words

from chb.figlib import figure


@figure("p6-12-three-long-chains", size=(FULL, 3.2), kind="molecule-3d",
        alt="Three tangled lines, each a chain of 1000 links with two rings at its ends. The ends are 20, 37 and 32 links apart. A "
        "bar shows the length of 32 links.")
def f(c):
    page(c, FULL, 3.2)
    for i, (seed, color) in enumerate(((1, WAY), (8, MANY), (2, FACTOR))):
        start(seed)
        chain = chain_in_space(1000)
        m = [mean([p[k] for p in chain]) for k in range(3)]
        end = sqrt(sum((a - b) ** 2 for a, b in zip(chain[0], chain[-1])))
        assert round(end) == (20, 37, 32)[i]
        flat = [place3(tuple(p[k] - m[k] for k in range(3)), -50, 20) for p in chain]
        x = 2.3 + 4.4 * i
        pts = [(x + 0.095 * u, 4.6 + 0.095 * v) for u, v, _ in flat]
        c.path(pts, color=color, width=0.6)
        for p in (pts[0], pts[-1]):
            c.circle(p, 0.16, color="ink", width=1.6, layer=MARK)
        words(c, x, 1.0, f"ends {end:.0f} links apart")
    k = 0.095 * sqrt(1000)
    c.segment((0.5, 0.35), (0.5 + k, 0.35), width=2.0)
    words(c, 0.7 + k, 0.35, "$\\sqrt{1000}$ = 32 links", pos="right", size=SMALL)
