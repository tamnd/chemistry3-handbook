"""F5, Chapter 10: one step of the game. Eight copies draw a number each, and a number under 4 sends a copy away."""

from _f5_10 import CHOSEN, FINE, LOST, STRUT, page, rule, says

from chb.figlib import FULL, figure


@figure("f5-10-one-step-one-chance", size=(FULL, 2.2), kind="story",
        alt="Three rows. Eight copies in the first row, filled dots. In the second row each has drawn a number: 6, 1, 8, 11, 10, 5, 12, 15. In the "
            "third row the question is whether the number is under 4. Only the second copy, with the 1, is, and it has become an open ring with "
            "the word gone. The other seven stay.")
def step(c):
    page(c, FULL, 2.2)
    ring, _ = rule(7, 5, 3, 16)
    drawn = ring[1:9]
    assert drawn == [6, 1, 8, 11, 10, 5, 12, 15] and sum(x < 4 for x in drawn) == 1
    for y, words in ((4.75, "eight copies"), (3.3, "each draws"), (1.5, "under 4?")):
        says(c, 0.2, y, words)
    for j, x in enumerate(drawn):
        px, goes = 3.3 + 1.33 * j, x < 4
        c.circle((px, 4.75), 0.3, n=40, color=CHOSEN, width=0.8, fill=CHOSEN)
        c.arrow((px, 4.35), (px, 3.75), color="muted", width=0.9)
        c.rounded_rect(px - 0.4, 2.95, px + 0.4, 3.65, 0.1, color=LOST if goes else "ink", width=1.6 if goes else 0.8, fill="white")
        c.text((px, 3.3), str(x), color=LOST if goes else "ink")
        c.arrow((px, 2.85), (px, 1.95), color=LOST if goes else "muted", width=1.6 if goes else 0.9)
        c.circle((px, 1.5), 0.3, n=40, color=LOST if goes else CHOSEN, width=1.4 if goes else 0.8, fill="white" if goes else CHOSEN)
        c.text((px, 0.75), STRUT + ("gone" if goes else "stays"), size=FINE, color=LOST if goes else "ink")
