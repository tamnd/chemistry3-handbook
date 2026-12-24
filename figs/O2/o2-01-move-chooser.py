"""O2, Chapter 1, fig:mov-chooser. The four entries of the chooser: who comes to methyl acetate, and the move that starts. interactive/move-chooser shows one at a time."""

from _o2 import MOVES, SAY, move, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 3.35
ENTRIES = (("A", "hydroxide-and-methyl-ethanoate", 1, 4, "hydroxide comes"), ("L", "hydroxide-and-methyl-ethanoate", 2, 4, "what it became"),
           ("H", "methoxide-and-methyl-ethanoate", 1, 5, "methoxide comes"), ("E", "ester-enolate-and-ester", 1, 2, "its enolate comes"))


@figure("o2-01-move-chooser", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four panels, each with curved arrows. A: hydroxide gives its pair to the carbon atom of C=O of methyl acetate. L: from the addition product the methoxide ion leaves. "
            "H: the methoxide ion takes a proton of the CH3 group beside C=O. E: the enolate of methyl acetate gives a pair to the carbon atom of C=O of a second molecule.")
def chooser(c):
    page(c, FULL, H)
    for k, (letter, name, state, pin, words) in enumerate(ENTRIES):
        x, y = 0.05 + 6.75 * (k % 2), 4.35 - 4.2 * (k // 2)
        c.rounded_rect(x, y, x + 6.6, y + 4.05, 0.12, color="light", width=0.8, fill="white")
        move(c, letter, x + 0.45, y + 3.6)
        say(c, x + 0.85, y + 3.6, words, pos="right")
        say(c, x + 6.4, y + 3.6, SAY[letter], MOVES[letter], "left")
        frame(c, molecules.mechanism(f"mechanisms/{name}.yaml"), state, x + {"A": 1.6, "L": 1.9, "H": 0.75, "E": 0.3}[letter], y + 1.35, pin=pin, bond=0.8 if letter == "E" else 0.9)
