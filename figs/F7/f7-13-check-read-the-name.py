"""F7, Chapter 13, fig:wlp-check-names. Three names of space groups with empty boxes."""

from _f7_13 import TURN, page

from chb.figlib import FULL, figure


@figure("f7-13-check-read-the-name", size=(FULL, 2.0), kind="drawing",
        alt="A table with three names of space groups: P 2 1 over c, F m 3 bar m, and P 2 1 2 1 2 1. Beside each name are three empty boxes with the headings lattice, crystal class, and signs with a push.")
def f(c):
    page(c, FULL, 2.0)
    for x, words in ((1.6, "name"), (5.0, "lattice"), (8.2, "crystal class"), (11.6, "signs with a push")):
        c.text((x, 4.65), words, size="small", color="mutedtext")
    for k, name in enumerate((r"P2_1/c", r"Fm\bar{3}m", r"P2_12_12_1")):
        y = 3.65 - 1.4 * k
        c.label((1.6, y), name, pos="center", color=TURN)
        for x, w in ((5.0, 1.0), (8.2, 1.35), (11.6, 1.55)):
            c.rounded_rect(x - w, y - 0.5, x + w, y + 0.5, 0.1, color="muted", fill="white", width=0.9)
