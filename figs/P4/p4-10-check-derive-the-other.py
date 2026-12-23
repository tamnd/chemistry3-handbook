"""P4, Chapter 10, fig:whl-check-derive. An invented chain with the carriers X and R, where R never goes back."""

from _p4_10 import FORMED, FULL, GREY, HIDDEN, USED, ball, card, lines, page, pair, ring, way

from chb.figlib import figure

P, R = (4.1, 3.3), 1.75


@figure("p4-10-check-derive-the-other", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="A wheel with a carrier X at the top and a carrier R at the bottom. On the right a molecule A goes in and a product P comes out, with "
            "the constant k2. On the left a molecule X2 goes in and a product RX comes out, with the constant k3. Beside it the start, X2 to two "
            "X, and the end, two X to X2. There is no arrow back.")
def other(c):
    page(c, FULL, 2.6)
    ring(c, P, R, 66, -66)
    ring(c, P, R, -114, -246)
    ball(c, P[0], P[1] + R, "X", USED, 0.36, dot=True)
    ball(c, P[0], P[1] - R, "R", FORMED, 0.36, dot=True)
    c.text(P, "invented", pos="center", color="muted")
    way(c, (P[0] + 2.9, P[1] + 0.9), (P[0] + R + 0.1, P[1] + 0.4), width=1.2)
    way(c, (P[0] + R + 0.1, P[1] - 0.4), (P[0] + 2.9, P[1] - 0.9), width=1.2)
    ball(c, P[0] + 3.3, P[1] + 0.95, "A", GREY)
    ball(c, P[0] + 3.3, P[1] - 0.95, "P", GREY)
    c.label((P[0] + R + 0.25, P[1]), "k_2", pos="right", gap=0, color="muted")
    way(c, (P[0] - 2.9, P[1] - 0.9), (P[0] - R - 0.1, P[1] - 0.4), width=1.2)
    way(c, (P[0] - R - 0.1, P[1] + 0.4), (P[0] - 2.9, P[1] + 0.9), width=1.2)
    pair(c, P[0] - 3.45, P[1] - 0.95, "X", "X", (USED, USED))
    pair(c, P[0] - 3.45, P[1] + 0.95, "R", "X", (FORMED, USED))
    c.label((P[0] - R - 0.25, P[1]), "k_3", pos="left", gap=0, color="muted")
    for y, head, up in ((4.7, "start", True), (1.7, "end", False)):
        card(c, 8.4, y - 1.2, 13.35, y + 1.2, HIDDEN)
        lines(c, 10.88, y + 0.75, head, color=HIDDEN)
        a, b = (9.35, 12.0) if up else (12.45, 9.7)
        pair(c, a, y - 0.15, "X", "X", (USED, USED))
        ball(c, b - (0.4 if up else 0.4), y - 0.15, "X", USED, dot=True)
        ball(c, b + (0.5 if up else 0.5), y - 0.15, "X", USED, dot=True)
        way(c, (10.15, y - 0.15), (11.15, y - 0.15)) if up else way(c, (10.75, y - 0.15), (11.7, y - 0.15))
        c.label((10.65 if up else 11.22, y - 0.15), "k_1" if up else "k_{-1}", pos="above", gap=3)
