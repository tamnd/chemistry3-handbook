"""P6, Chapter 12, fig:ups-sliders. The still pictures of the moving figure: bells of work with a spread of 1, 2 and 3 kT."""

from _p6_12 import ENERGY, FULL, SMALL, WAY, bell, curve, graph, page, pi, sqrt, under, words

from chb.figlib import figure


@figure("p6-12-fast-or-slow-sliders", size=(FULL, 2.7), kind="graph",
        alt="Three bells of the work minus the free energy. For a spread of 1 kT the middle lies 0.5 above the free energy, for 2 kT "
        "it lies 2 above, for 3 kT 4.5 above. The part of the bell below the free energy is filled: 31, 16 and 7 percent.")
def f(c):
    page(c, FULL, 2.7)
    for i, (s, below) in enumerate(((1, 31), (2, 16), (3, 7))):
        m = s * s / 2
        x = 0.6 + 4.4 * i
        g = graph(c, (x, 1.35, x + 3.9, 5.3), (-6, 14), (0, 0.44), (-5, 0, 5, 10), [], "work $-\\ \\Delta A$, in $kT$", "")

        def f(w, m=m, s=s):
            return bell(w, m, s) / (s * sqrt(2 * pi))
        step = 0.001
        assert round(100 * step * sum(f(-step * (j + 0.5)) for j in range(9000))) == below
        under(c, g, f, -6, 0, ENERGY, k=0.45)
        curve(c, g, f, -6, 14, WAY, width=1.8)
        c.segment(g(0, 0), g(0, 0.43), width=1.3)
        c.segment(g(m, 0), g(m, f(m)), color=WAY, width=0.9, dash="dashed")
        words(c, x + 3.9, 6.35, f"spread {s} $kT$", pos="left")
        words(c, x + 3.9, 5.8, f"waste {m:g} $kT$", pos="left", color=WAY)
        words(c, x + 3.9, 4.9, f"{below} \\% below", pos="left", size=SMALL, color=ENERGY)
