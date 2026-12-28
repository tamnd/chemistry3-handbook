"""Q2, Chapter 6, fig:ens-three-methods. The constant of the shift with the energies of three methods."""

from _q2_06 import FULL, GRADIENT, HF, HYBRID, SMALL, figure, filled, graph, log10, page, words
from _q2_06_runs import book, change, constant, shift

H = 3.3
THREE = {"HF": ("Hartree-Fock", HF, "dotted"), "PBE": ("PBE", GRADIENT, "dashed"), "B3LYP": ("B3LYP", HYBRID, "solid")}
WAVES = shift("B3LYP")


@figure("q2-06-three-methods-one-constant", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.35, 11.6, 7.2), (0.6, 3.5), (-2, 12), [1, 1.5, 2, 2.5, 3], [0, 4, 8, 12], r"1000 K$/T$", "$K_p$",
              yticklabels=["1", "$10^4$", "$10^8$", "$10^{12}$"])
    for m, (name, color, dash) in THREE.items():
        e = change(shift(m))["E"]
        pts = [(1000 / t, log10(constant(change(WAVES, t, e)["G"], t))) for t in range(290, 1621, 10)]
        c.path([g(*p) for p in pts], color=color, width=1.6, **({} if dash == "solid" else {"dash": dash}))
        words(c, g(3.5, 0)[0] + 0.1, g(0, pts[0][1])[1], name, pos="right", size=SMALL, color=color)
    for t, v in book().items():
        filled(c, g(1000 / t, log10(constant(v, t))))
    words(c, g(3.5, 0)[0] + 0.1, g(0, 5.0)[1], "tables", pos="right", size=SMALL)
