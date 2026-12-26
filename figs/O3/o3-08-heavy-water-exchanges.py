"""O3, Chapter 8, fig:kie-exchange. Glucose in heavy water: deuterium on oxygen, hydrogen on carbon."""

from _o3_08 import FULL, HEAVY, LIGHT, cut, figure, page, say
RING = {1: (8.6, 2.75), 2: (7.5, 1.6), 3: (5.0, 1.6), 4: (3.9, 2.75), 5: (5.0, 3.9), 0: (7.5, 3.9)}
UP = {1: "OD", 2: "H", 3: "OD", 4: "H", 5: "", 0: ""}
DOWN = {1: "H", 2: "OD", 3: "H", 4: "OD", 5: "H", 0: ""}


def words(c, x, y, t):
    if t == "OD":
        c.text((x - 0.14, y), "O")
        c.text((x + 0.17, y), "D", color=HEAVY)
    else:
        c.text((x, y), t, color=LIGHT)


@figure("o3-08-heavy-water-exchanges", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="The ring of glucose with all its atoms. Each of the five OH groups has become OD. The seven hydrogen atoms on carbon, five on the ring "
            "and two on C6, are still H.")
def exchanges(c):
    page(c, FULL, 2.4)
    order = [1, 2, 3, 4, 5, 0]
    for a, b in zip(order, order[1:] + order[:1], strict=True):
        front = {a, b} == {2, 3}
        c.path(list(cut(RING[a], RING[b], 0.25 if a == 0 else 0, 0.25 if b == 0 else 0)[:2]), color="ink", width=2.8 if front else 1.3)
    c.text(RING[0], "O")
    for n in (1, 2, 3, 4, 5):
        x, y = RING[n]
        for s, t in ((1, UP[n]), (-1, DOWN[n])):
            if t:
                c.segment((x, y), (x, y + s * 0.62), color="ink", width=1.1)
                words(c, x, y + s * 0.85, t)
        if n != 5:
            say(c, x + (0.32 if n == 1 else -0.32 if n == 4 else 0.3 if n == 3 else -0.3), y + (0 if n in (1, 4) else 0.28), str(n), "mutedtext")
    x, y = RING[5]
    c.segment((x, y), (x, y + 0.62), color="ink", width=1.1)
    c.text((x, y + 0.85), "C")
    c.segment((x - 0.2, y + 0.85), (x - 0.65, y + 0.85), color="ink", width=1.1)
    c.segment((x + 0.2, y + 0.85), (x + 0.65, y + 0.85), color="ink", width=1.1)
    c.segment((x, y + 1.08), (x, y + 1.45), color="ink", width=1.1)
    words(c, x - 0.86, y + 0.85, "H")
    words(c, x, y + 1.68, "H")
    words(c, x + 1.0, y + 0.85, "OD")
    say(c, x + 0.32, y + 0.12, "5", "mutedtext")
    c.text((10.35, 4.3), "D", color=HEAVY)
    say(c, 10.65, 4.3, "5 on oxygen", pos="right")
    c.text((10.35, 3.6), "H", color=LIGHT)
    say(c, 10.65, 3.6, "7 on carbon", pos="right")
    say(c, 0.3, 4.3, "in D$_2$O", "mutedtext", "right")
