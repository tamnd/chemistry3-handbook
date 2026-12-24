"""O2, Chapter 1, fig:mov-problem-missing. Two molecules of methyl acetate and a base, with one empty frame."""

from _o2 import page
from _o2_01 import GREY, frame, say

from chb.figlib import FULL, figure, molecules

H = 3.3
B, E = molecules.mechanism("mechanisms/methoxide-and-methyl-ethanoate.yaml"), molecules.mechanism("mechanisms/ester-enolate-and-ester.yaml")


@figure("o2-01-problem-one-move-missing", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four frames. 1: a methoxide ion and methyl acetate. 2: the enolate of methyl acetate and a second molecule of methyl acetate. 3: an empty frame with a question mark. "
            "4: a longer molecule with a C=O group in the middle and an ester group at the end, and a methoxide ion.")
def missing(c):
    page(c, FULL, H)
    for k, (rec, state, pin, dx) in enumerate(((B, 1, 5, 0.65), (E, 1, 2, 0.15), (None, 0, 0, 0), (E, 3, 2, 0.35))):
        x, y = 0.05 + 6.75 * (k % 2), 4.3 - 4.2 * (k // 2)
        c.rounded_rect(x, y, x + 6.6, y + 4.0, 0.12, color="light" if rec else GREY, width=0.8, dash="solid" if rec else "dashed", fill="white")
        say(c, x + 0.25, y + 3.6, f"\\textbf{{{k + 1}}}", pos="right")
        if rec:
            frame(c, rec, state, x + dx, y + 1.5, pin=pin, bond=0.8, arrows=False)
        else:
            say(c, x + 3.3, y + 1.9, r"\textbf{?}", GREY)
