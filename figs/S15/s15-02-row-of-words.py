"""S15, Chapter 2, fig:doz-row-of-words. Five cards with words that are numbers."""

from _s15 import MARK, STRUT, page
from _s15_02 import N_A, egg, sheets, words

from chb.figlib import FULL, figure, tint

W, GAP = 2.5, 0.2
LONG = f"{int(N_A):,}".split(",")
LONG = f"{602214076 * 10 ** 15:,}".split(",")
assert len(LONG) == 8 and 602214076 * 10 ** 15 == 602214076000000000000000


def shoe(c, x, y, s):
    pts = [(0, 0), (1, 0), (1.02, 0.14), (0.8, 0.28), (0.52, 0.36), (0.4, 0.58), (0.05, 0.58), (0, 0.3)]
    c.path([(x + s * a, y + s * b) for a, b in pts], closed=True, width=0.8, fill=tint("#7C3F1D", 0.6))
    c.segment((x, y + 0.08 * s), (x + 1.01 * s, y + 0.08 * s), width=0.6)


@figure("s15-02-row-of-words", size=(FULL, 2.1), kind="drawing",
        alt="Five cards in a row. Pair: two shoes, 2. Dozen: twelve eggs, 12. Gross: a box with twelve rows of twelve dots, 144. Ream: a pack of paper, 500. "
            "The last card has a question mark, the word mole, and the number 602,214,076,000,000,000,000,000 on three lines.")
def row(c):
    page(c, FULL, 2.1)
    for k, (word, number) in enumerate((("pair", "2"), ("dozen", "12"), ("gross", "144"), ("ream", "500"), ("mole", ""))):
        x = 0.08 + k * (W + GAP)
        last = word == "mole"
        c.rounded_rect(x, 0.1, x + W, 5.2, 0.12, width=1.6 if last else 0.8, color=MARK if last else "ink", fill="white")
        m = x + W / 2
        if word == "pair":
            shoe(c, m - 0.95, 3.25, 1.25)
            shoe(c, m - 0.3, 3.75, 1.25)
        elif word == "dozen":
            for i in range(4):
                for j in range(3):
                    egg(c, m - 0.84 + 0.56 * i, 3.3 + 0.62 * j, 0.22)
        elif word == "gross":
            c.rounded_rect(m - 0.98, 3.0, m + 0.98, 4.96, 0.05, width=0.8, fill=tint("ink", 0.92))
            for i in range(12):
                for j in range(12):
                    c.circle((m - 0.825 + 0.15 * i, 3.155 + 0.15 * j), 0.05, width=0.2, fill="ink")
        elif word == "ream":
            sheets(c, m - 1.05, 3.35, 1.65, 12, step=0.075, slant=0.45)
        else:
            c.text((m, 4.0), "?", size="Large")
        c.text((m, 2.35), STRUT + word, pos="center", size="large", color=MARK if last else "ink")
        if last:
            words(c, m, 1.55, [",".join(LONG[:3]) + ",", ",".join(LONG[3:6]) + ",", ",".join(LONG[6:])], step=0.45, pos="center", size="small")
        else:
            c.text((m, 1.35), STRUT + number, pos="center", size="large")
