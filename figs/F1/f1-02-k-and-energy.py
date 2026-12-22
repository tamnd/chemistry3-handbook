"""F1, Chapter 2, fig:lgs-k-and-energy. The standard Gibbs energy and the equilibrium constant at 25 °C on two rulers."""

from _f1_02 import BLUE, GREEN, RED, TEN_STEP

from chb.figlib import FULL, figure


@figure("f1-02-k-and-energy", size=(FULL, 1.95), kind="graph",
        alt="Two rulers, one above the other. The upper has the energy from plus 20 to minus 50 kilojoules per mole, and the lower has K "
            "from ten to the minus 3 to ten to the 8. Dashed lines join minus 20 with 3,200, minus 40 with ten million, and 0 with 1.")
def k_and_energy(c):
    unit, x0, hi, lo = 0.27, 1.5, 5.0, 1.6
    at = lambda g: x0 + unit * (20 - g)
    c.segment((at(20), hi), (at(-50), hi), color=BLUE, width=1.1)
    for g in range(20, -51, -5):
        big = g % 10 == 0
        c.tick((at(g), hi), (0, 1), length=6 if big else 3.5, color=BLUE, width=0.9)
        if big:
            c.label((at(g), hi), f"{g}" if g <= 0 else f"+{g}", pos="above", gap=5, tick=True)
    kx = lambda e: at(-TEN_STEP * e)
    c.segment((at(20), lo), (at(-50), lo), color=GREEN, width=1.1)
    for e in range(-3, 9):
        c.tick((kx(e), lo), (0, 1), length=6, color=GREEN, width=0.9)
        c.label((kx(e), lo), f"10^{{{e}}}" if e else "1", pos="below", gap=5, tick=True)
    for g in (0, -20, -40):
        c.segment((at(g), hi - 0.25), (at(g), lo + 0.25), color=RED, width=0.9, dash="dashed")
    c.label((at(-20), 3.3), r"3.2 \times 10^3", pos="right", gap=4, color=RED)
    c.label((at(-40), 3.3), r"1.0 \times 10^7", pos="right", gap=4, color=RED)
    c.label((at(0), 3.3), "K = 1", pos="right", gap=4, color=RED)
    c.label((at(20) - 0.4, hi), r"\Delta_{\mathrm{r}} G^\circ", pos="left", gap=0)
    c.label((at(20) - 0.4, lo), "K", pos="left", gap=0)
    c.text((at(-50) + 0.1, hi - 0.85), "kJ/mol", pos="left", gap=0)
