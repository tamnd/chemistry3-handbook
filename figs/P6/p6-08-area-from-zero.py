"""P6, Chapter 8, fig:qui-area. The entropy of copper below 10 kelvin, as an area with two parts."""

from _p6_08 import COPPER, COPPER_EDGE, CUBE, FULL, GAMMA, MANY, WAY, dots, graph, page, tint, words

from chb.figlib import figure


@figure("p6-08-area-from-zero", size=(FULL, 2.9), kind="graph",
        alt="The heat of copper divided by the temperature, from 0 to 10 kelvin. A flat strip of the height 0.695 belongs to the electrons. "
        "Above it a field grows with the square and belongs to the atoms. Dots of measurements follow its edge.")
def f(c):
    page(c, FULL, 2.9)
    a, g0 = 1000 * CUBE / COPPER_EDGE**3, 1000 * GAMMA
    electrons, atoms = GAMMA * 10, a * 10**3 / 3 / 1000
    assert f"{electrons:.5f}" == "0.00695" and 0.0158 < atoms < 0.0163 and f"{electrons + atoms:.3f}" == "0.023", (electrons, atoms)
    g = graph(c, (1.4, 1.35, 12.7, 6.4), (0, 10.4), (0, 6.2), range(0, 11, 2), range(0, 7), "$T$ / K", "$C_p/T$ in mJ/(K$^2$ mol)")
    c.path([g(0, 0), g(10, 0), g(10, g0), g(0, g0)], closed=True, color=MANY, width=0.8, fill=tint(MANY, 0.6))
    top = [g(0.25 * i, g0 + a * (0.25 * i) ** 2) for i in range(41)]
    c.path([*top, g(10, g0)], closed=True, color=WAY, width=1.0, fill=tint(WAY, 0.8))
    dots(c, g, [(t, 1000 * q / t) for t, q in COPPER if t <= 10], r=0.085)
    words(c, *g(8.0, 1.8), "atoms: 0.016 J/(K mol)", color=WAY)
    words(c, *g(5.0, 0.34), "electrons: 0.007 J/(K mol)")
    words(c, *g(0.4, 4.4), "area from 0 to 10 K: 0.023 J/(K mol)", pos="right")
