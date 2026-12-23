"""S15, Chapter 10, fig:lit-ratio-says-nothing-about-poison. Four gases, their ratio, and the danger."""

from _s15 import STRUT, page, table
from _s15_10 import AIR, F, MASS

from chb.figlib import FULL, figure


@figure("s15-10-ratio-says-nothing-about-poison", size=(FULL, 2.35), kind="drawing",
        alt="A table with three columns: gas, times as heavy as air, and what it can do. Helium 0.14: no poison, but where it is there is no oxygen, and a person passes out without a warning. Methane 0.55: no poison, but its mixture with air can explode, and much of it leaves no room for oxygen. Carbon monoxide 0.97: a poison without a smell that can kill before anybody notices it. Carbon dioxide 1.52: much of it does harm by itself, and it can push the air out of a low room.")
def draw(c):
    page(c, FULL, 2.35)
    rows = (("He", ["no poison, but where it is there is no oxygen:", "you pass out without a warning"]),
            ("CH4", ["no poison, but its mixture with air can explode,", "and much of it leaves no room for oxygen"]),
            ("CO", ["a poison without a smell, it can kill", "before you notice it"]),
            ("CO2", ["much of it does harm by itself,", "and it can push the air out of a low room"]))
    say = [[F[g], f"{MASS[g] / AIR:.2f}", (lambda t: lambda c, x, y: [c.text((x - 4.0, y + 0.21 - 0.42 * k), STRUT + s, pos="right", gap=0) for k, s in enumerate(t)])(t)] for g, t in rows]
    table(c, 0.25, 5.8, [1.8, 2.7, 8.4], say, heads=["gas", "against air", "what it can do to you"], high=1.23, head=0.6)
