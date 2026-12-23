"""A1, Chapter 14, fig:qua-lab-setup. The table of the home lab: a closed bottle, a coin, a pocket scale, a sheet with twenty lines and a folded paper with the secret day."""

from _a1_14 import METAL, balance, bottle, lines, page, paper, tint, words

from chb.figlib import FULL, figure


@figure("a1-14-lab-morning-weight", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A table. On a small scale stands a closed bottle of water with the label: Lab, not a drink. The scale shows 62.41 gram. Beside it lies a coin. Then a sheet with twenty numbered lines, of which three are filled, and a folded paper with the words: "
            "secret day, do not open.")
def table(c):
    page(c, FULL, 2.3)
    c.polygon([(0.1, 0.75), (13.35, 0.75), (13.35, 0.98), (0.1, 0.98)], fill="#D8C3A5", color="#8B6B43", width=0.7)
    c.rounded_rect(0.6, 0.98, 3.8, 1.75, 0.1, fill="#E5E7EB", color="ink", width=0.9)
    c.polygon([(0.75, 1.75), (3.65, 1.75), (3.65, 1.87), (0.75, 1.87)], fill="#9CA3AF", color="ink", width=0.7)
    c.polygon([(1.35, 1.12), (3.05, 1.12), (3.05, 1.6), (1.35, 1.6)], fill="#E8F3E8", color="muted", width=0.6)
    words(c, (2.2, 1.36), "62.41 g")
    bottle(c, 2.2, 1.87, w=2.0, h=2.5, words=("Lab,", "not a drink"), full=0.7)
    words(c, (2.2, 4.75), "the closed bottle", colour="mutedtext")
    c.polygon([(4.7, 0.98), (5.6, 0.98), (5.6, 1.1), (4.7, 1.1)], fill=METAL, color="ink", width=0.7)
    words(c, (5.15, 1.45), "the coin", colour="mutedtext")
    paper(c, 6.3, 1.15, 3.7, 4.3, fold=0.4, fill="#FFFEFA")
    words(c, (6.5, 5.08), r"\textbf{day\quad bottle\quad coin}", pos="right")
    for k in range(17):
        y = 3.2 - 0.115 * k
        c.segment((6.5, y), (9.8, y), color="light", width=0.7)
    for k, row in enumerate(("1\\quad\\ 62.41\\quad\\ 7.50", "2\\quad\\ 62.40\\quad\\ 7.49", "3\\quad\\ 62.42\\quad\\ 7.50")):
        words(c, (6.62, 4.53 - 0.51 * k), row, pos="right")
    words(c, (8.15, 5.75), "twenty lines", colour="mutedtext")
    c.polygon([(10.6, 1.6), (13.1, 1.6), (13.1, 3.4), (10.6, 3.4)], fill="#F4E9D2", color="#8B6B43", width=0.9)
    c.path([(10.6, 3.4), (11.85, 2.75), (13.1, 3.4)], color="#8B6B43", width=0.9)
    lines(c, 11.85, 2.4, ("secret day:", "do not open"))
    words(c, (11.85, 3.75), "the folded paper", colour="mutedtext")
