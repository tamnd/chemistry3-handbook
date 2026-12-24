"""P6, Chapter 4, fig:mon-against-mass. The computed entropy of six gases against the logarithm of the mass."""

from _p6_04 import FACTOR, FULL, GREY, MARK, MASS_OF, SMALL, entropy, entropy_of_translation, graph, log10, page, words

from chb.figlib import figure


@figure("p6-04-entropy-against-mass", size=(FULL, 2.8), kind="graph",
        alt="A straight line on a scale of powers for the mass from 3 to 300 u. On it lie helium 126.15, neon 146.33, argon "
            "154.85, krypton 164.09, xenon 169.69 and mercury 174.97 joules per kelvin and mole.")
def f(c):
    page(c, FULL, 2.8)
    marks = (3, 10, 30, 100, 300)
    f = graph(c, (1.6, 1.35, 12.6, 5.9), (log10(3), log10(300)), (120, 180), [log10(m) for m in marks], (120, 140, 160, 180),
              "mass of an atom / u", "entropy of a mole / (J/(K mol))", xticklabels=[str(m) for m in marks])
    f.curve(lambda x: entropy_of_translation(10**x), log10(3), log10(300), color=FACTOR, width=1.5)
    for g, s in (("He", 126.15), ("Ne", 146.33), ("Ar", 154.85), ("Kr", 164.09), ("Xe", 169.69), ("Hg", 174.97)):
        assert abs(entropy(g) - s) < 0.006, g
        x, y = f(log10(MASS_OF[g]), entropy(g))
        c.circle((x, y), 0.09, color=FACTOR, width=1.2, fill="white", layer=MARK)
        words(c, x + 0.18, y - 0.28, f"{g} {s:.2f}" if g != "Hg" else f"{g} {s:.2f}", pos="right", size=SMALL)
    words(c, 2.1, 5.45, "all points computed", pos="right", size=SMALL, color=GREY)
