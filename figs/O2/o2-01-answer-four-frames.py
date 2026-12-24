"""O2, Chapter 1, fig:mov-answer-frames. The four frames of the problem with their arrows and letters."""

from _o2 import TRAFFIC, move, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 3.3
FOUR = (("hydroxide-and-acetone", 1, 5, 0.75), ("acetone-enolate-and-methanal", 1, 2, 1.0), ("acetone-enolate-and-methanal", 2, 2, 0.75), ("acetone-enolate-and-methanal", 3, 2, 0.85))


@figure("o2-01-answer-four-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The four frames with curved arrows. Between frame 1 and frame 2 stands the letter H, between 2 and 3 the letter E, and between 3 and 4 a grey circle for traffic.")
def four(c):
    page(c, FULL, H)
    for k, (name, state, pin, dx) in enumerate(FOUR):
        x, y = 0.05 + 6.95 * (k % 2), 4.3 - 4.2 * (k // 2)
        c.rounded_rect(x, y, x + 6.4, y + 4.0, 0.12, color="light", width=0.8, fill="white")
        say(c, x + 0.25, y + 3.6, f"\\textbf{{{k + 1}}}", pos="right")
        frame(c, molecules.mechanism(f"mechanisms/{name}.yaml"), state, x + dx, y + 1.5, pin=pin, bond=0.88, arrows=True)
    for letter, x, y in (("H", 6.72, 6.3), ("E", 6.72, 4.2)):
        move(c, letter, x, y, r=0.26)
    c.circle((6.72, 2.1), 0.27, color=TRAFFIC, width=1.0, fill="white")
    c.label((6.72, 2.1), "\\mathrm{H^+}", pos="center", color=TRAFFIC)
