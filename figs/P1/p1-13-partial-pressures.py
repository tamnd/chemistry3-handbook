"""P1, Chapter 13, fig:gas-partial-pressures. Air as nitrogen, oxygen and argon that share one box."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import particles

SHARE = {"N2": 0.78084, "O2": 0.209476, "Ar": 0.00934}  # dry air, U.S. Standard Atmosphere 1976, Table 3
COUNT = {s: round(100 * x) for s, x in SHARE.items()}
assert COUNT == {"N2": 78, "O2": 21, "Ar": 1} and sum(COUNT.values()) == 100
KPA = {s: 100 * x for s, x in SHARE.items()}
assert [round(v, 1) for v in KPA.values()] == [78.1, 20.9, 0.9]

SIZE = 0.17                                             # the radius of an atom in the drawing


def crowd(c, box, contents, seed):
    """The particles at random in the box, each with its mark, and argon, which has none, plain."""
    names = [s for s, n in contents.items() for _ in range(n)]
    k = SIZE / 0.5
    bodies = {s: [(k * particles.radius(e), k * x, k * y) for e, x, y in particles.shape(s)] for s in contents}
    ch.box(c, *box)
    for s, (x, y, turn) in zip(names, particles.scatter([bodies[s] for s in names], box, seed, 0.05), strict=True):
        ch.molecule(c, (x, y), s, r=SIZE, turn=turn, show="none" if s == "Ar" else "mark")


@figure("p1-13-partial-pressures", size=(FULL, 2.4), kind="particles",
        alt="Four boxes of one size. The first has 78 nitrogen molecules and 78.1 kPa, the second 21 oxygen molecules "
            "and 20.9 kPa, the third one argon atom and 0.9 kPa. The fourth box, the sum, is air with all 100 "
            "particles and 100 kPa.")
def partial_pressures(c):
    w, h, step = 6.6, 7.4, 8.6
    for i, (s, n) in enumerate(COUNT.items()):
        x = step * i
        crowd(c, (x, 0, x + w, h), {s: n}, 2 + i)
        c.text((x + w / 2, h + 0.8), {"N2": "nitrogen", "O2": "oxygen", "Ar": "argon"}[s])
        c.label((x + w / 2, -0.9), rf"{KPA[s]:.1f}\ \mathrm{{kPa}}", pos="center")
        c.label((x + w + 1.0, h / 2), "+" if i < 2 else "=", pos="center")
    x = 3 * step
    crowd(c, (x, 0, x + w, h), COUNT, 9)
    c.text((x + w / 2, h + 0.8), "air")
    c.label((x + w / 2, -0.9), r"100\ \mathrm{kPa}", pos="center")
    ch.not_to_scale(c, (1.5 * step + w / 2, -2.2))
