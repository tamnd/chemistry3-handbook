"""O2, Chapter 7, fig:ald-problem-spots. A plate with four spots and their molar masses. A model for the page, not a measurement."""

from _o2_07 import FULL, figure, page, say

WIDTH = 0.9 * FULL
H = 2.2


@figure("o2-07-problem-mixture-of-four", size=(WIDTH, H), aspect="auto", kind="drawing",
        alt="A narrow plate with a starting line near its foot and four round spots above each other. Beside them stand the molar masses, from the top: 116.2, 102.1, 102.1 and 88.1 grams per mole.")
def draw(c):
    page(c, WIDTH, H)
    c.rounded_rect(3.2, 0.2, 5.6, 5.4, 0.06, color="ink", width=1.0, fill="#F8F6F0")
    c.segment((3.35, 0.8), (5.45, 0.8), color="mutedtext", width=0.8)
    c.segment((3.35, 5.05), (5.45, 5.05), color="mutedtext", width=0.6, dash="dashed")
    for y, mass in ((4.15, "116.2"), (3.2, "102.1"), (2.55, "102.1"), (1.6, "88.1")):
        c.circle((4.4, y), 0.23, color="ink", width=0.7, fill="#C9C2B2")
        c.segment((4.75, y), (6.2, y), color="light", width=0.7)
        say(c, 6.35, y, mass + r"~g/mol", pos="right")
