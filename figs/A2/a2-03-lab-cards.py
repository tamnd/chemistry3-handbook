"""A2, Chapter 3, fig:twp-lab-cards. One round of the card game: two draws with the card put back, a sum, and a mark in one of three piles."""

from _a2_03 import FULL, GREY, INK, MASS, STRUT, figure, math, np, page, tint

def pip(c, x, y, r, heart):
    """The sign on a card: a heart, or a club from three circles and a foot."""
    if heart:
        t = np.linspace(0, 2 * math.pi, 60)
        c.polygon([(x + r * 0.06 * 16 * math.sin(a) ** 3, y + r * 0.06 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in t],
                  color=None, fill="#BE123C")
        return
    for dx, dy in ((0, 0.45), (-0.45, -0.15), (0.45, -0.15)):
        c.circle((x + r * dx, y + r * dy), 0.42 * r, n=30, color=INK, fill=INK, width=0.5)
    c.polygon([(x - 0.12 * r, y), (x + 0.12 * r, y), (x + 0.3 * r, y - 0.95 * r), (x - 0.3 * r, y - 0.95 * r)], color=None, fill=INK)


@figure("a2-03-lab-cards", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two playing cards lie side by side: a heart with the number 37 below it and a club with the number 35. Between "
            "them an arrow says back into the pack and mix. An arrow leads to the sum 72. On the right are three rows for 70, "
            "72 and 74 with tally marks, and the new mark stands in the row of 72.")
def lab_cards(c):
    page(c, FULL, 2.7)
    for x, heart, words in ((1.5, True, "37"), (5.6, False, "35")):
        c.rounded_rect(x - 1.05, 1.9, x + 1.05, 5.0, 0.18, color="ink", width=1.2, fill="white")
        pip(c, x, 3.45, 0.75, heart)
        pip(c, x - 0.72, 4.6, 0.22, heart)
        pip(c, x + 0.72, 2.3, 0.22, heart)
        c.text((x, 1.4), STRUT + r"\textbf{" + words + "}", size="large")
        c.text((x, 0.75), STRUT + ("$^{37}$Cl" if heart else "$^{35}$Cl"))
    c.arrow((2.75, 3.45), (4.35, 3.45), color="ink", width=1.4)
    c.text((3.55, 4.25), STRUT + "put back,")
    c.text((3.55, 3.85), STRUT + "mix")
    c.text((1.5, 5.45), STRUT + "first draw")
    c.text((5.6, 5.45), STRUT + "second draw")
    c.arrow((6.85, 3.45), (7.65, 3.45), color="ink", width=1.4)
    for k, (words, marks) in enumerate((("70", 7), ("72", 5), ("74", 1))):
        y = 4.7 - 1.25 * k
        on = k == 1
        c.rounded_rect(7.85, y - 0.5, 13.3, y + 0.5, 0.1, color=MASS if on else GREY, width=1.6 if on else 0.8, fill=tint(MASS, 0.88) if on else "white")
        c.text((8.45, y), STRUT + r"\textbf{" + words + "}", size="large")
        x = 9.3
        for j in range(marks):
            if j % 5 == 4:
                c.segment((x - 0.95, y - 0.2), (x - 0.05, y + 0.2), color="ink", width=1.5)
                x += 0.25
                continue
            new = on and j == marks - 1
            c.segment((x, y - 0.28), (x, y + 0.28), color=MASS if new else "ink", width=1.5)
            x += 0.24
    c.text((10.6, 1.25), STRUT + "three piles of marks")
    c.text((7.25, 3.95), STRUT + "72")
