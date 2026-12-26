"""A3, Chapter 14: lab three envelopes."""

from _a3_14 import ANALYTE, page, rect, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-lab-three-envelopes", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left: three closed envelopes with the numbers 1, 2 and 3. Then a row of six stacks of cards. The first has fourteen "
            "cards, and each stack is thinner than the one before. Between them stand the numbers of the five questions. The last "
            "stack is one card.")
def lab_three_envelopes(c):
    page(c, FULL, 2.4)
    for k in range(3):
        x, y = 0.3 + 0.35 * k, 3.95 - 1.35 * k
        rect(c, x, y, x + 2.2, y + 1.4, tint("#A16207", 0.8 - 0.05 * k), "#A16207", layer=2 + k)
        c.path([(x, y + 1.4), (x + 1.1, y + 0.75), (x + 2.2, y + 1.4)], color="#A16207", width=1.0, layer=2 + k)
        c.text((x + 1.1, y + 0.38), str(k + 1), pos="center", gap=0, layer=6)
    for k, n in enumerate((14, 8, 6, 4, 2, 1)):
        x = 4.0 + 1.62 * k
        for j in range(n):
            y = 1.5 + 0.15 * j
            c.polygon([(x, y), (x + 0.95, y), (x + 1.15, y + 0.42), (x + 0.2, y + 0.42)], fill="white", color=ANALYTE, width=0.8, layer=2)
        words(c, x + 0.55, 1.05, f"{n}")
        if k < 5:
            c.arrow((x + 1.12, 4.45), (x + 1.68, 4.45), color="ink", width=1.1)
            c.circle((x + 1.4, 4.95), 0.28, fill=tint("#A16207", 0.8), color="#A16207", width=1.0)
            words(c, x + 1.4, 4.95, str(k + 1))
    words(c, 8.65, 5.65, "five questions", "#A16207")
    words(c, 8.65, 0.5, "cards that are left")
