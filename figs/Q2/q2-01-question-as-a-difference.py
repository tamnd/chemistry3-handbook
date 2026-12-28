"""Q2, Chapter 1, fig:pln-question-as-difference. Four questions, each with its two sides."""
from _q2_01 import ETHANOL, FORCE, FULL, HYBRID, card, ethanol, figure, lines, math, middle, np, page, structure, tint

BUTANE = structure("structures/butane.yaml")


def bent_butane():
    """Butane with its last CH3 group turned by 120 degrees about the middle bond."""
    from chb.figlib.models import mo
    m = mo.solid(BUTANE)
    xyz = np.array(m[1], float)
    a, b = xyz[1], xyz[2]
    k = (b - a) / np.linalg.norm(b - a)
    side = [i for i in range(len(xyz)) if (xyz[i] - b) @ k > -0.35 and i != 2 and np.linalg.norm(xyz[i] - a) > 1.7]
    t = math.radians(115)
    for i in side:
        v = xyz[i] - b
        xyz[i] = b + v * math.cos(t) + np.cross(k, v) * math.sin(t) + k * (k @ v) * (1 - math.cos(t))
    return xyz


@figure("q2-01-question-as-a-difference", size=(FULL, 3.4), kind="drawing",
        alt="Four rows. Each has a question on the left and two boxes with a minus sign between them. One shape and another: butane bent and butane straight. Before and after: ether and ethanol. "
            "Without and with: ethane and propane. Here and there: one ethanol molecule in a blue medium and one in empty space.")
def questions(c):
    page(c, FULL, 3.4)
    rows = (("Which shape more often?", "bent minus straight"), ("Does it give heat?", "after minus before"), ("Is it harder to turn with", r"one more CH$_3$? with minus without"),
            ("Is it stronger in water?", "in water minus in the gas"))
    ether, ethane, propane = (structure(f"structures/{n}.yaml") for n in ("dimethyl-ether", "ethane", "propane"))
    pairs = (((BUTANE, bent_butane()), (BUTANE, None)), ((ETHANOL, ethanol()), (ether, None)), ((propane, None), (ethane, None)), ((ETHANOL, ethanol()), (ETHANOL, ethanol())))
    for i, ((a, b), pair) in enumerate(zip(rows, pairs, strict=True)):
        y = 7.55 - 2.1 * i
        lines(c, 0.2, y + 0.22, a, b, pos="right")
        for j, (mol, xyz) in enumerate(pair):
            x = 7.35 + 4.15 * j
            wet = i == 3 and j == 0
            card(c, x - 1.65, y - 0.92, x + 1.65, y + 0.92, color=HYBRID, fill=tint("#3B82F6", 0.8) if wet else "white", width=0.9)
            middle(c, mol, turn=15, tilt=20, scale=0.42 if mol is BUTANE else 0.47, at=(x, y), xyz=xyz)
        c.segment((9.3, y), (9.55, y), color=FORCE, width=2.0)
