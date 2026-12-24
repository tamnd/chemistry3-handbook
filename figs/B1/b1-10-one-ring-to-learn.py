"""B1, Chapter 10, fig:swe-one-ring. Beta-D-glucose as a chair with numbers, and the same chair with all hydrogen atoms."""

from _b1 import page
from _b1_10 import CENTRE, Chair, say
from chb.figlib import FULL, figure

H = 2.1


@figure("b1-10-one-ring-to-learn", size=(FULL, H), kind="structure",
        alt="Two drawings of the same six-ring of glucose as a chair. On the left the corners have the numbers 1 to 5, with the ring oxygen atom between 1 and 5, and carbon 6 outside. All four OH groups and the CH2OH group point outward, flat. On the right the hydrogen atoms are added: at each carbon atom of the ring one H stands upright, two up and three down.")
def f(c):
    page(c, FULL, H)
    Chair(c, 3.35, 2.85, size=1.38, numbers=True)
    Chair(c, 10.0, 2.85, size=1.38, hydrogens=True)
    say(c, 3.35, 0.35, "five groups, all flat")
    say(c, 10.05, 0.35, "upright: only H", CENTRE)
