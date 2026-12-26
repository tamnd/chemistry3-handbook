"""O2, Chapter 11, fig:dzn-coupling. The anion of phenol and the benzenediazonium ion, in two steps with curved arrows."""

from _o2 import page, state
from _o2_11 import say

from chb.figlib import FULL, figure, molecules

H = 3.5
B = 0.66


@figure("o2-11-coupling-as-chapter-ten", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two steps with curved arrows. Step 1: a pair of the oxygen atom moves towards the ring, a double bond moves on, and a pair of the ring goes to the outer nitrogen atom of the diazonium ion, opposite the oxygen atom. A pair of the triple bond goes to the inner nitrogen atom. "
            "Then the carbon atom has both H and the bridge N=N. Step 2: hydroxide takes H, and the pairs go back until the oxygen atom has its minus again. At the end two rings are joined by N=N, and there is a molecule of water.")
def steps(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/phenoxide-and-benzenediazonium.yaml")
    state(c, m, 1, 0.1, 6.9, bond=B, pairs=(7, 8))
    c.path([(7.0, 6.9), (7.75, 6.9)], color="ink", width=0.8, arrow="->")
    say(c, 7.37, 7.25, "step 1")
    state(c, m, 2, 8.15, 6.9, bond=B, pairs=(7, 8, 9, 18))
    c.path([(1.6, 2.4), (2.35, 2.4)], color="ink", width=0.8, arrow="->")
    say(c, 1.97, 2.75, "step 2")
    state(c, m, 3, 3.0, 2.4, bond=B, pairs=(7, 8, 9, 18))
    say(c, 2.9, 4.75, "the ring gives a pair to the outer N")
    say(c, 10.6, 4.75, "a base takes H")
    say(c, 9.0, 2.4, "both rings are calm,", pos="right")
    say(c, 9.0, 1.9, "and N=N is the bridge", pos="right")
