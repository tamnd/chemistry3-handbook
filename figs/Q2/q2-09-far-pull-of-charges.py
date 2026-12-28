"""Q2, Chapter 9, fig:spr-far-pull. The pull of two charges and the pull of two argon atoms against the distance."""

from _q2_09 import COULOMB, EPSILON, FIELD, FULL, HYBRID, MARK, SIGMA, graph, log10, page, words

from chb.figlib import figure


@figure("q2-09-far-pull-of-charges", size=(FULL, 2.9), kind="graph",
        alt="Two straight lines on paper with powers of ten on both sides, distance from 0.4 to 3.2 nanometres, size of the energy from "
            "one hundred-thousandth to one thousand kilojoules per mole. The line of the charges plus and minus 0.4 falls slowly, from 56 to 7. The "
            "line of the pull of argon falls steeply, from 1.7 to 0.0000066.")
def fig(c):
    page(c, FULL, 2.9)
    ticks = range(-5, 4)
    f = graph(c, (1.7, 1.35, 9.8, 6.5), (log10(0.4), log10(3.2)), (-5.5, 3), [log10(v) for v in (0.4, 0.8, 1.6, 3.2)], ticks,
              "distance / nm", "size of the energy / (kJ/mol)", xat=-5.5, xticklabels=["0.4", "0.8", "1.6", "3.2"],
              yticklabels=[f"$10^{{{t}}}$" if t % 2 else "" for t in ticks])
    q = 0.4
    charges = lambda r: COULOMB * q * q / r
    argon_pull = lambda r: 4 * EPSILON * (SIGMA / r) ** 6
    print("charges", [round(charges(r), 2) for r in (0.4, 0.8, 1.6, 3.2)], "argon", [argon_pull(r) for r in (0.4, 0.8, 1.6, 3.2)])
    for g, hue, dash in ((charges, HYBRID, "solid"), (argon_pull, FIELD, "dashed")):
        c.path([f(log10(r), log10(g(r))) for r in (0.4, 3.2)], color=hue, width=2.0, dash=dash)
        for r in (0.4, 0.8, 1.6, 3.2):
            c.circle(f(log10(r), log10(g(r))), 0.08, color=hue, width=0.6, fill=hue, layer=MARK)
    words(c, 10.05, f(0, 1.1)[1] + 0.25, "charges +0.4", pos="right", color=HYBRID)
    words(c, 10.05, f(0, 1.1)[1] - 0.22, "and $-$0.4", pos="right", color=HYBRID)
    words(c, 10.05, f(0, -3.9)[1] + 0.25, "pull of two", pos="right", color=FIELD)
    words(c, 10.05, f(0, -3.9)[1] - 0.22, "argon atoms", pos="right", color=FIELD)
