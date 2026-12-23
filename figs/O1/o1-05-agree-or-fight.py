"""O1, Chapter 5, fig:trn-agree. The two chairs of trans- and of cis-1,2-dimethylcyclohexane, with the gauche pairs of each."""

from _o1_05r import GAUCHE, OUTWARD, UPRIGHT, draw_chair, page, words

from chb.figlib import FULL, figure

H = 3.3
TRANS, CIS = {1: {"up": "CH3"}, 2: {"down": "CH3"}}, {0: {"down": "CH3"}, 1: {"down": "CH3"}}
CHAIRS = (("trans", TRANS, 0, 1), ("trans", TRANS, 1, 4), ("cis", CIS, 0, 3), ("cis", CIS, 1, 3))    # a flip changes the high corners (0 or 1), never a side
assert [round(n * GAUCHE, 1) for *_, n in CHAIRS] == [3.8, 15.2, 11.4, 11.4]


@figure("o1-05-agree-or-fight", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four chairs with two methyl groups on neighbour corners. trans: both outward, one gauche pair, 3.8 kilojoules per mole; and both upright, four "
            "pairs, 15.2. cis: one outward and one upright in both chairs, three pairs, 11.4 each.")
def agree(c):
    page(c, FULL, H)
    for k, (name, groups, high, n) in enumerate(CHAIRS):
        x, y = 4.2 + 6.0 * (k % 2), 6.35 - 4.2 * (k // 2)
        draw_chair(c, (x, y), groups, 1.05, high, colors=(UPRIGHT, OUTWARD))
        words(c, x, y - 1.7, (f"{n} gauche pair" + ("s" if n > 1 else "")) + rf": ${n * GAUCHE:.1f}$ kJ/mol")
        if k % 2 == 0:
            words(c, 0.9, y, rf"\textit{{{name}}}")
            c.path([(x + 2.35, y + 0.08), (x + 3.55, y + 0.08)], color="ink", width=0.9, arrow="->")
            c.path([(x + 3.55, y - 0.08), (x + 2.35, y - 0.08)], color="ink", width=0.9, arrow="->")
