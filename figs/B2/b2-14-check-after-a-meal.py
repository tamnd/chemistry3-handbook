"""B2, Chapter 14, check after a meal."""

from _b2_14 import BLOOD, DOOR, GREY, LIVER_INK, MUSCLE_INK, page, sugar, tint, words

from chb.figlib import FULL, figure

H = 3.0


@figure("b2-14-check-after-a-meal", size=(FULL, H), kind="story",
        alt="Two rows of two cells. State 1: a muscle cell with two doors in its wall and four in bubbles, and a liver cell that gives glucose to the blood from a small tree. State 2: a muscle cell with six doors in the wall and glucose going in, and a liver cell that takes glucose and has a large tree.")
def f(c):
    page(c, FULL, H)
    for j, y in enumerate((3.85, 0.2)):
        words(c, 0.75, y + 1.7, f"State {j + 1}")
        c.rounded_rect(1.65, y, 13.3, y + 3.45, 0.12, fill=tint(BLOOD, 0.9), color=None)
        for x, w, t, ink in ((1.95, 4.6, "muscle", MUSCLE_INK), (8.4, 4.6, "liver", LIVER_INK)):
            c.rounded_rect(x, y + 0.25, x + w, y + 2.35, 0.3, fill="#FEF7ED", color=ink, width=2.0)
            words(c, x + (0.25 if t == "muscle" else w - 0.25), y + 0.6, t, ink, pos="right" if t == "muscle" else "left")
        up = 6 if j else 2
        for k in range(6):
            x = 2.5 + 0.7 * k
            z = y + 2.35 if k < up else y + (1.3 if k % 2 else 0.8)
            if k >= up:
                c.circle((x, z), 0.33, fill="white", color="#92400E", width=1.5)
            for s in (-1, 1):
                c.rounded_rect(x + s * 0.13 - 0.07, z - 0.16, x + s * 0.13 + 0.07, z + 0.16, 0.04, fill=tint(DOOR, 0.35), color=DOOR, width=1.0)
            if k < up:
                c.arrow((x, z + 0.55), (x, z - 0.5), color="#A16207", width=1.4)
                sugar(c, x, z + 0.75, 0.13)
        n = 11 if j else 4
        for k in range(n):
            sugar(c, 8.95 + 0.3 * (k % 6), y + 0.75 + 0.34 * (k // 6), 0.15)
        words(c, 9.0, y + 1.75, "glycogen", GREY, pos="right")
        x = 11.9
        a, b = (y + 2.95, y + 1.7) if j else (y + 1.7, y + 2.95)
        c.arrow((x, a), (x, b), color="#A16207", width=2.6)
        sugar(c, x + 0.45, y + 2.85, 0.15)
        sugar(c, x + 0.45, y + 1.75, 0.15)
        words(c, 7.35, y + 2.9, "blood", BLOOD)
