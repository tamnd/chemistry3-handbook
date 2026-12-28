"""Q2, Chapter 7, fig:cnf-opening. A drawing: single molecules in a thin beam of cold gas, and the list of twelve valleys with two that were seen (blanco2004, barone2023)."""
from _q2_07 import FULL, GREY, HYBRID, INK, alanine, arrow, figure, molecule, np, page, rect, tint, turned, words

SEEN = ("I", "IIa")


@figure("q2-07-opening-two-of-twelve", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="On the left a narrow opening sends out a thin beam in which four single molecules of alanine fly far from each other. A blue wave crosses the beam. On the right stand twelve boxes in three rows. Two of them are filled and carry the names I and IIa. The other ten are empty and carry a question mark.")
def opening(c):
    page(c, FULL, 3.1)
    y = 4.5
    rect(c, 0.15, y - 1.3, 0.75, y - 0.22, color=GREY, fill=GREY)
    rect(c, 0.15, y + 0.22, 0.75, y + 1.3, color=GREY, fill=GREY)
    c.path([(0.75, y - 0.2), (7.2, y - 1.5), (7.2, y + 1.5), (0.75, y + 0.2)], closed=True, color=tint(GREY, 0.8), fill=tint(GREY, 0.92), width=0.3)
    for x, dy, s, size, turn in ((1.75, 0.02, 4, 0.2, 0), (3.05, 0.2, 2, 0.24, 120), (4.5, -0.45, 4, 0.28, 200), (6.1, 0.5, 2, 0.32, 40)):
        molecule(c, turned(alanine(s), 0, 2, 3), (x, y + dy), scale=size, turn=turn, tilt=20, size=0.85)
    t = np.linspace(0, 1, 120)
    c.path([(5.35 + 0.13 * np.sin(2 * np.pi * 9 * v), 1.4 + 6.0 * v) for v in t], color=HYBRID, width=1.3)
    words(c, 5.35, 7.6, "microwaves", color=HYBRID)
    words(c, 2.3, 1.4, "thin, cold gas", color=GREY)
    arrow(c, (1.2, 0.95), (3.4, 0.95), color=GREY)
    words(c, 10.5, 7.1, "twelve places on the list", color=INK)
    k = 0
    for j in range(3):
        for i in range(4):
            x, z = 8.15 + 1.25 * i, 5.15 - 1.25 * j
            full = k < 2
            rect(c, x, z, x + 1.05, z + 1.05, color=HYBRID if full else GREY, fill=HYBRID if full else None, k=0.7, width=1.2 if full else 0.8)
            words(c, x + 0.525, z + 0.525, SEEN[k] if full else "?", color=INK if full else GREY)
            k += 1
    words(c, 10.5, 1.9, "two were seen", color=HYBRID)
    words(c, 10.5, 1.4, "where are the other ten?", color=GREY)
