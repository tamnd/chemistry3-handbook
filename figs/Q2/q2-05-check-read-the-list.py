"""Q2, Chapter 5, fig:sad-check-lists. Four invented lists of wavenumbers of a molecule with four atoms."""
from _q2_05 import FULL, STRUT, card, figure, lines, num, page

LISTS = {"A": (612, 830, 1190, 1455, 3010, 3105), "B": (-1310, -420, 1060, 1385, 2990, 3040),
         "C": (-940, 705, 1120, 1480, 2975, 3090), "D": (540, 980, 1390, 1720, 3050)}


@figure("q2-05-check-read-the-list", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Four cards with lists of wavenumbers. A: 612, 830, 1190, 1455, 3010, 3105. B: −1310, −420, 1060, 1385, 2990, 3040. C: −940, 705, 1120, 1480, 2975, 3090. D: 540, 980, 1390, 1720, 3050.")
def chart(c):
    page(c, FULL, 1.95)
    for i, (name, waves) in enumerate(LISTS.items()):
        x = 0.35 + 3.3 * i
        card(c, x, 0.25, x + 2.9, 4.7, color="muted")
        lines(c, x + 1.45, 4.25, name)
        c.segment((x + 0.3, 3.85), (x + 2.6, 3.85), color="light", width=0.7)
        for j, w in enumerate(waves):
            c.text((x + 2.0, 3.45 - 0.55 * j), STRUT + num(w, 0), pos="left", gap=0)
    assert [sum(w < 0 for w in v) for v in LISTS.values()] == [0, 2, 1, 0] and len(LISTS["D"]) == 5
