"""Q2, Chapter 6, fig:ens-problem-heavy. One valley with the lowest level of light and of heavy hydrogen."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, WAVEFUNCTION, figure, graph, num, page, pi, sqrt, words

H = 2.75
LIGHT = 4401.213                                         # 1/cm, data/Q1/diatomic-constants
HEAVY = LIGHT * sqrt(1.00782503 / 2.01410178)
K = 0.5 * 1.00782503 / 2 * num.U * (2 * pi * num.LIGHT * LIGHT) ** 2 * num.N_A / 1000 * 1e-24        # kJ/mol for one pm squared
assert f"{HEAVY:.0f}" == "3113" and f"{num.zero(LIGHT):.1f}" == "26.3"


@figure("q2-06-problem-heavy-hydrogen", size=(FULL, H), kind="energy-profile",
        alt="A valley for the distance of the two atoms, from 50 to 100 picometres, drawn as a parabola. Two horizontal lines are the lowest levels. The upper line belongs to light hydrogen, 26.3 kilojoules per mole above the bottom. "
            "The lower line belongs to heavy hydrogen, and its height is asked.")
def f(c):
    page(c, H)
    g = graph(c, (1.3, 1.4, 9.0, 5.9), (50, 98), (0, 60), [50, 60, 70, 80, 90], [0, 20, 40, 60], "distance of the two atoms in pm", r"$E$ in kJ/mol above the bottom")
    c.path([g(74.1 + d / 2, K * (d / 2) ** 2) for d in range(-46, 47) if K * (d / 2) ** 2 <= 60], width=1.8)
    for wave, color, s in ((LIGHT, WAVEFUNCTION, r"H$_2$: 26.3 kJ/mol"), (HEAVY, HYBRID, r"D$_2$: $\ldots\ldots$ kJ/mol")):
        e = num.zero(wave)
        w = sqrt(e / K)
        c.segment(g(74.1 - w, e), g(74.1 + w, e), color=color, width=2.0)
        c.segment(g(74.1 + w, e), g(98, e), color=color, width=0.7, dash="dotted")
        words(c, 9.2, g(0, e)[1], s, pos="right", color=color)
    words(c, 9.2, 5.6, ["The curve is the same", "for both molecules."], pos="right", size=SMALL, color=GREY)
