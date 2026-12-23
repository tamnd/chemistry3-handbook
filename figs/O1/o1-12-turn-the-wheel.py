"""O1, Chapter 12, fig:rad-turn-the-wheel. The same box after 0, 1, 2 and 3 turns of the wheel: one radical in each."""

import math

from _o1_12 import page, words

from chb.figlib import FULL, figure, particles

H = 2.75
LINK = {s: particles.TOUCH * (particles.radius("C") + particles.radius(s)) for s in ("H", "Cl")}
SHAPES = {"CH3Cl": [("C", 0, 0), ("Cl", LINK["Cl"], 0)] + [("H", LINK["H"] * math.cos(a), LINK["H"] * math.sin(a)) for a in (math.pi / 2, math.pi, -math.pi / 2)]}


def after(n):
    """The box after n turns: three methane and three chlorine molecules at the start, and one chlorine atom."""
    return {k: v for k, v in {"CH4": 3 - n, "Cl2": 3 - n, "HCl": n, "CH3Cl": n, "Cl": 1}.items() if v}


@figure("o1-12-turn-the-wheel", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four boxes, after 0, 1, 2 and 3 turns. The first holds three molecules of methane, three of chlorine and one chlorine atom. With each "
            "turn one methane and one chlorine go and one hydrogen chloride and one chloromethane come. In every box there is one chlorine "
            "atom, and it has a ring.")
def turn_the_wheel(c):
    page(c, FULL, H)
    for n in range(4):
        particles.conserved(after(0), after(n))
        x = 0.25 + 3.3 * n
        v = particles.box(c, x, 1.9, x + 3.05, 6.2)
        particles.fill(c, v, after(n), r=0.32, state="gas", seed=5 + n, shapes=SHAPES)
        words(c, x + 1.52, 6.55, {0: "at the start", 1: "after 1 turn"}.get(n, f"after {n} turns"))
    particles.key(c, (0.95, 1.1), ["CH4", "Cl2", "HCl", "CH3Cl", "Cl"], r=0.32, step=2.42, shapes=SHAPES)
