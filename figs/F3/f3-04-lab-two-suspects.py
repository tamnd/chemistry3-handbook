"""F3, Chapter 4, fig:tru-lab-two-suspects. The water meets the syringe and the scale, and the ten coins meet the scale only."""

from _f3_01 import COIN
from _f3_04 import LATER, MEAN, READ, kitchen_scale, tint

from chb.figlib import FULL, figure

EXPECTED, SHOWN = 49.86, 50.7                          # g, the numbers of the text for 50 mL, the second one simulated
COINS = 10 * COIN
SHOWN_COINS = round(1.015 * COINS, 1)
assert (f"{COINS:.1f}", SHOWN_COINS) == ("75.2", 76.3) and 0.012 < SHOWN / EXPECTED - 1 < 0.018


@figure("f3-04-lab-two-suspects", size=(FULL, 2.7), kind="apparatus",
        alt="Two tests side by side. On the left a syringe empties water into a cup on a kitchen scale. The scale shows 50.7 grams, and 49.86 were "
            "expected. Below it stand two suspects, the syringe and the scale. On the right ten coins lie on the same scale. It shows 76.3 "
            "grams, and 75.2 were expected. Below it stands one suspect, the scale.")
def lab_two_suspects(c):
    for x, value in ((0, SHOWN), (11.2, SHOWN_COINS)):
        top = kitchen_scale(c, x, 0, f"{value:.1f} g", w=6.4)
        if x == 0:
            c.polygon([(x - 0.93, top + 0.7), (x - 1.0, top + 0.02), (x + 1.0, top + 0.02), (x + 1.07, top + 0.7)][::-1], fill=tint(READ, 0.6), color="none", width=0)
            c.path([(x - 1.15, top + 1.6), (x - 0.98, top), (x + 0.98, top), (x + 1.15, top + 1.6)], color=READ, width=1.1)
            y = top + 1.95
            c.polygon([(x - 0.09, y), (x + 0.09, y), (x + 0.09, y + 0.4), (x - 0.09, y + 0.4)], width=0.8, fill="white")
            c.polygon([(x - 0.38, y + 0.4), (x + 0.38, y + 0.4), (x + 0.38, y + 2.3), (x - 0.38, y + 2.3)], width=0.9, fill="white")
            c.polygon([(x - 0.33, y + 0.45), (x + 0.33, y + 0.45), (x + 0.33, y + 1.3), (x - 0.33, y + 1.3)], fill=tint(READ, 0.6), color="none", width=0)
            c.segment((x - 0.36, y + 1.36), (x + 0.36, y + 1.36), width=2.2)
            c.segment((x, y + 1.36), (x, y + 2.85), width=1.2)
            c.segment((x - 0.42, y + 2.85), (x + 0.42, y + 2.85), width=1.6)
            c.text((x + 0.75, y + 1.4), "syringe", pos="right", gap=0)
            c.text((x + 1.45, top + 0.8), "water, 50 mL", pos="right", gap=0)
            c.text((x - 0.75, y + 1.75), "safety glasses", pos="left", gap=0, color=MEAN)
            c.text((x - 0.75, y + 1.05), "on, both of you", pos="left", gap=0, color=MEAN)
        else:
            for j in range(2):
                for i in range(5):
                    a, b = x + (-0.85 if j == 0 else 0.85), top + 0.02 + 0.24 * i
                    c.polygon([(a - 0.65, b), (a + 0.65, b), (a + 0.65, b + 0.2), (a - 0.65, b + 0.2)], fill=tint(LATER, 0.4), color=LATER, width=0.6)
            c.text((x, top + 1.75), "ten coins of one kind", gap=0)
    for x, good, words in ((0, f"expected: {EXPECTED} g", ("the syringe", "the scale")), (11.2, f"expected: about {COINS:.1f} g", ("the scale",))):
        c.text((x, -0.55), good, gap=0)
        c.text((x, -1.45), "who can be wrong?", gap=0, color="muted")
        n = len(words)
        for i, w in enumerate(words):
            a = x + (i - (n - 1) / 2) * 3.5
            c.rounded_rect(a - 1.6, -2.85, a + 1.6, -2.0, 0.12, color=MEAN, width=0.9, fill=tint(MEAN, 0.85))
            c.text((a, -2.43), w, gap=0)
