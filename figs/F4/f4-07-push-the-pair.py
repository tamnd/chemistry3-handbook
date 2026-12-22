"""F4, Chapter 7, fig:arr-push. The second arrow of the proton step, put at a wrong place, and the electrons round each atom.

The moving figure has the same table: three tails, three heads, one pair that belongs together.
"""

from _f4_arrows import WRONG, bent, put
from _f4_tags import cross, hook, page

from chb.figlib import FULL, figure, molecules

H = 1.9
ROOM = {"O": 8, "H": 2, "C": 8, "O2": 8}
TAILS = {1: ("O", "H"), 2: ("O", "C"), 3: ("C", "O2")}      # the bond that gives the pair
HEADS = {1: "O", 2: "H", 3: "C"}                            # the atom that keeps the pair


def around(tail, head):
    """The electrons round the atoms when the first arrow is drawn and the second one goes from the tail to the head."""
    n = {"O": 8, "H": 4, "C": 8, "O2": 8}
    for a in TAILS[tail]:
        n[a] -= 2
    n[HEADS[head]] += 2
    return n


@figure("f4-07-push-the-pair", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Acetic acid and the hydroxide ion. The first arrow is right. The second one is wrong: it starts at the bond of oxygen "
            "and hydrogen and ends at the hydrogen atom. The count beside it: 6 electrons round oxygen, with room for 8; 4 round "
            "hydrogen, with room for 2; 8 round carbon, with room for 8.")
def push_the_pair(c):
    page(c, FULL, H)
    right = [(t, h) for t in TAILS for h in HEADS if around(t, h) == ROOM]
    assert right == [(1, 1)]
    step = molecules.mechanism("mechanisms/ethanoic-acid-hydroxide.yaml")
    d, at = put(c, step, 1, 0.3, 2.45, bond=1.35, arrows=False, letters=(1, 2))
    h, o, b = at(5), at(4), at(6)
    pair = min(d.pairs[step.states[0].index[6]], key=lambda p: p[0])
    bent(c, pair + [-0.08, 0.05], h + [0.2, 0.08], -0.35, "muted", width=1.0)
    bent(c, (h + o) / 2 + [0.05, -0.1], h + [0.05, -0.2], -0.32, WRONG, width=1.1)
    x = 9.1
    n = around(1, 2)
    for k, (name, words) in enumerate((("O", "O of the acid"), ("H", "H"), ("C", "C"))):
        y = 3.35 - 0.75 * k
        good = n[name] == ROOM[name]
        c.text((x, y), words, pos="right", gap=0)
        c.text((x + 2.95, y), str(n[name]) + " of " + str(ROOM[name]), pos="center", color="ink" if good else WRONG)
        (hook if good else cross)(c, x + 3.95, y, r=0.14)
    c.text((x, 4.15), "electrons around", pos="right", gap=0, color="muted")
    assert b[0] > h[0]
