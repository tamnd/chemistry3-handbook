"""Q2, Chapter 1, fig:pln-alanine. The neutral molecule of alanine in the gas and the form with two charges in water."""
from _q2_01 import BLUE, FORCE, FULL, RED, card, figure, lines, middle, np, page, structure, tint

from chb.figlib.models import mo

GAS, WATER = structure("structures/alanine-l.yaml"), structure("structures/alanine-zwitterion.yaml")


@figure("q2-01-alanine-in-two-worlds", size=(FULL, 2.7), kind="molecule-3d",
        alt="Two panels with one molecule each. Left, alanine in the gas: a carboxylic acid group with its hydrogen atom and an NH2 group. Right, on blue ground, alanine in water: the proton sits at the nitrogen atom, "
            "NH3 has a positive charge and CO2 a negative one. Orange rings mark the proton that has moved.")
def worlds(c):
    page(c, FULL, 2.7)
    card(c, 0.15, 0.7, 6.55, 6.7)
    card(c, 6.95, 0.7, 13.3, 6.7, fill=tint("#3B82F6", 0.88))
    lines(c, 3.35, 0.35, "in the gas: no charges", color="muted")
    lines(c, 10.1, 0.35, "in water: two charges", color="muted")
    gas = np.array(mo.solid(GAS)[1], float)
    n = gas[2]
    pull = sum((gas[i] - n) / np.linalg.norm(gas[i] - n) for i in (1, 10, 11))
    both = np.vstack([gas[:12], n - 1.02 * pull / np.linalg.norm(pull)])          # the proton of the acid group sits at the free side of the nitrogen atom
    WATER.record["space"] = {"xyz": both.tolist()}
    p = middle(c, GAS, 20, 15, 0.85, (3.35, 3.75))
    q = middle(c, WATER, 20, 15, 0.85, (10.1, 3.75))
    for place in (p[12], q[12]):
        c.circle(place, 0.27, color=FORCE, width=1.6)
    c.text(q[2] + (-0.45, -0.3), "+", color=BLUE)
    c.text((q[4] + q[5]) / 2 + (0.45, 0.1), "−", color=RED)
