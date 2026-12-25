"""E2, Chapter 7: two glasses of river water and what is left when each litre dries."""

from _e2_07 import FINE, FULL, GREY, figure, ground, heap, page, tumbler, words

H = 2.55


@figure("e2-07-opening-two-rivers", size=(FULL, H), kind="drawing",
        alt="Two halves beside each other. Left a glass of water from the Mississippi, an arrow with the word dries, and a heap of white salts, about 205 milligrams. Right a glass from the Amazon, the same arrow, and a much smaller heap, about 22 milligrams.")
def draw(c):
    page(c, FULL, H)
    for x, name, mg, seed in ((0.0, "Mississippi", 205, 4), (6.85, "Amazon", 21.7, 7)):
        words(c, x + 3.3, 6.05, r"\large " + name)
        tumbler(c, x + 1.35, 1.2, 1.9, 3.6, 0.82)
        words(c, x + 1.35, 0.75, "a litre of water", size=FINE)
        c.arrow((x + 2.65, 2.6), (x + 3.85, 2.6), width=1.8)
        words(c, x + 3.25, 2.95, "dries", size=FINE)
        ground(c, x + 4.0, x + 6.45, 1.2, GREY, 0.12)
        heap(c, x + 5.22, 1.2, 0.9 * mg / 205, seed=seed)
        words(c, x + 5.22, 0.55, f"about {mg:.0f} mg")
    c.segment((6.68, 0.5), (6.68, 6.3), color="light", width=1.0)
