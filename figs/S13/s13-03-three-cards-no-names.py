"""S13, Chapter 3, fig:zed-three-cards. Three things on a table, and one atom from each of them on a card."""

from _s13 import page
from _s13_03 import row

from chb.figlib import FULL, figure, tint


@figure("s13-03-three-cards-no-names", size=(FULL, 2.95), kind="drawing",
        alt=("Above: a wide bottle with white mist that runs down its side, a pencil, and a piece of old wood. Below: three cards "
             "with counted balls. Card A has 6 protons, 6 neutrons and 6 electrons. Card B has 6 protons, 8 neutrons and 6 "
             "electrons. Card C has 7 protons, 7 neutrons and 6 electrons."))
def cards(c):
    page(c, FULL, 2.95)
    c.segment((0.3, 4.35), (13.1, 4.35), color="muted", width=0.8)
    # the pencil
    c.polygon([(5.1, 4.55), (7.6, 4.55), (7.6, 4.95), (5.1, 4.95)], color="ink", width=0.8, fill=tint("#CA8A04", 0.35))
    c.polygon([(7.6, 4.55), (8.3, 4.75), (7.6, 4.95)], color="ink", width=0.8, fill=tint("#CA8A04", 0.8))
    c.polygon([(8.05, 4.68), (8.3, 4.75), (8.05, 4.82)], color="ink", width=0.5, fill="ink")
    # the old wood
    c.polygon([(9.8, 4.4), (12.4, 4.4), (12.7, 5.0), (12.3, 5.9), (11.3, 5.7), (10.1, 6.0), (9.65, 5.2)], color="ink", width=0.8, fill=tint("#7C2D12", 0.55))
    for k in range(4):
        y = 4.65 + 0.3 * k
        c.curve([(9.85, y), (10.7, y + 0.1), (11.6, y - 0.06), (12.4, y + 0.06)], color="#7C2D12", width=0.6)
    # the bottle with the mist
    c.path([(1.2, 4.4), (1.2, 5.9), (1.55, 6.3), (1.55, 6.8), (2.65, 6.8), (2.65, 6.3), (3, 5.9), (3, 4.4)], closed=True, color="ink", width=0.9,
           fill=tint("#6B7280", 0.75))
    c.text((2.1, 5.2), "nitrogen", pos="center", size="footnotesize")
    for x, y, r in ((1.8, 6.95, 0.24), (2.2, 7.05, 0.28), (2.6, 6.85, 0.24), (3, 6.45, 0.24), (3.3, 5.95, 0.22), (3.45, 5.4, 0.2), (3.55, 4.85, 0.18)):
        c.circle((x, y), r, color=tint("#1D4ED8", 0.6), width=0.5, fill=tint("#1D4ED8", 0.93))
    for x, name, p, n, e in ((0.25, "A", 6, 6, 6), (4.7, "B", 6, 8, 6), (9.15, "C", 7, 7, 6)):
        c.rounded_rect(x, 0.2, x + 4.05, 3.95, 0.12, color="muted", width=0.9, fill="white")
        c.text((x + 2.02, 3.62), rf"\textbf{{Card {name}}}", pos="center")
        for y, kind, many, words in ((2.65, "p", p, "protons"), (1.62, "n", n, "neutrons"), (0.59, "e", e, "electrons")):
            c.text((x + 0.2, y + 0.42), f"{many} {words}", pos="right", gap=0, size="footnotesize")
            row(c, kind, many, x + 0.4, y)
