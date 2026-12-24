"""O2, Chapter 1, fig:mov-check-end. Methanal between two ions, for a check question."""

from _o2 import page
from _o2_01 import S3, ink, say

from chb.figlib import FULL, figure

H = 1.15


@figure("o2-01-check-which-end", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A sodium ion with a plus and a chloride ion with a minus stand on the left. On the right is a molecule of methanal with an empty place with a question mark on each side of it.")
def ends(c):
    page(c, FULL, H)
    y = 1.5
    for x, words, colour in ((1.0, "Na^+", ink("N")), (3.0, "Cl^-", ink("Cl"))):
        c.circle((x, y), 0.55, color=colour, width=1.0, fill="white")
        c.label((x, y), f"\\mathrm{{{words}}}", pos="center", color=colour)
    x, b = 8.6, 0.95
    for s in (-0.055, 0.055):
        c.segment((x + 0.22, y + s), (x + 1.1 - 0.2, y + s), color="ink", width=1.0)
    for s in (1, -1):
        c.segment((x - 0.12, y + 0.21 * s), (x - b / 2 + 0.1, y + s * (S3 * b - 0.18)), color="ink", width=1.0)
        c.label((x - b / 2, y + s * S3 * b), "\\mathrm{H}", pos="center")
    c.label((x, y), "\\mathrm{C}", pos="center")
    c.label((x + 1.1, y), "\\mathrm{O}", pos="center", color=ink("O"))
    for q in (x - 1.75, x + 2.45):
        c.circle((q, y), 0.55, color="#6B7280", width=0.9, dash="dashed", fill="white")
        say(c, q, y, "?", "mutedtext")
