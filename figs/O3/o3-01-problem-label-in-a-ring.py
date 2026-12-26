"""O3, Chapter 1: problem label in a ring."""

from _o3_01 import IN, OUT, general, heavy, math, page

from chb.figlib import FULL, figure

RING = "[C:4]1(=[O:5])[O:6][CH2:7][CH2:8][CH2:9][CH2:10][CH2:11]1"
R7 = 0.5 / math.sin(math.pi / 7)
SPOTS = {n: (R7 * math.cos(math.pi / 2 + 2 * math.pi * (k + 0.5) / 7 + 2 * math.pi / 7), R7 * math.sin(math.pi / 2 + 2 * math.pi * (k + 0.5) / 7 + 2 * math.pi / 7)) for k, n in enumerate((4, 6, 7, 8, 9, 10, 11))}
SPOTS[5] = tuple((1 + 1 / R7) * v for v in SPOTS[4])


@figure("o3-01-problem-label-in-a-ring", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="A ring of seven atoms: a carbon atom with a double bond to an oxygen atom, an oxygen atom in the ring, and five CH2 "
            "groups. Beside it a hydroxide ion with the small number 18 at its oxygen atom.")
def problem_label_in_a_ring(c):
    page(c, FULL, 1.75)
    d, at = general(c, RING, SPOTS, 3.2, 2.2, bond=1.05, colours={6: OUT})
    e, on = general(c, "[OH-:2]", {2: (0, 0)}, 8.7, 2.2, colours={2: IN})
    heavy(c, on(2), side=(-0.08, 0.45))
