"""O2, Chapter 1, fig:mov-problem-frames. A reaction in four frames without arrows."""

from _o2 import page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 3.3
FOUR = (("hydroxide-and-acetone", 1, 5, 0.75), ("acetone-enolate-and-methanal", 1, 2, 1.0), ("acetone-enolate-and-methanal", 2, 2, 0.75), ("acetone-enolate-and-methanal", 3, 2, 0.85))


@figure("o2-01-problem-four-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four frames with numbers. 1: a hydroxide ion and acetone with one of its H atoms drawn. 2: an ion with a C=C bond and a minus on oxygen, and methanal. 3: a longer chain with C=O at one end and an oxygen atom with a minus at the other end, and water. 4: the same chain with an OH group, and a hydroxide ion.")
def four(c):
    page(c, FULL, H)
    for k, (name, state, pin, dx) in enumerate(FOUR):
        x, y = 0.05 + 6.95 * (k % 2), 4.3 - 4.2 * (k // 2)
        c.rounded_rect(x, y, x + 6.4, y + 4.0, 0.12, color="light", width=0.8, fill="white")
        say(c, x + 0.25, y + 3.6, f"\\textbf{{{k + 1}}}", pos="right")
        frame(c, molecules.mechanism(f"mechanisms/{name}.yaml"), state, x + dx, y + 1.5, pin=pin, bond=0.88, arrows=False)
