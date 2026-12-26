"""P5, Chapter 3, fig:rgd-summary-map. From one comb to five answers, and what each answer needs."""

from _p5_03 import FULL, JUMP, LOST, RIGHT, SHAKE, TURN, figure, page, say

from _p5_ideas import box

H = 3.1
ROWS = (("a length", "two lines and the masses", TURN, "solid"), ("two lengths", "a second isotope", SHAKE, "dashed"), ("the temperature", "the lengths of two teeth", JUMP, "dotted"),
        ("the dipole", "an electric field", RIGHT, "dash dot"), ("how stiff the bond is", "a line far up in the comb", LOST, "solid"))


@figure("p5-03-summary-map", size=(FULL, H), kind="drawing",
        alt="A box with a comb at the left. Five arrows lead from it to five boxes. Length: two lines and the masses. Two lengths: a second isotope. Temperature: the lengths of two teeth. Dipole: an electric field. Stiffness: a line far up in the comb.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 2.6, 2.9, 5.2, 0.15, color="ink", width=1.3)
    say(c, 1.55, 4.8, "one comb", pos="center", size="normalsize")
    c.segment((0.45, 3.0), (2.65, 3.0), width=0.9)
    for k, h in enumerate((0.25, 0.7, 1.15, 1.3, 1.1, 0.7, 0.35)):
        c.segment((0.65 + 0.3 * k, 3.0), (0.65 + 0.3 * k, 3.0 + h), color=TURN, width=1.6)
    for k, (word, need, colour, dash) in enumerate(ROWS):
        y = 6.85 - 1.47 * k
        c.path([(2.95, 3.9 + 0.42 * (2 - k)), (4.1, y), (9.15, y)], color=colour, width=1.3, dash=dash)
        c.arrow((9.1, y), (9.35, y), color=colour, width=1.3)
        say(c, 4.35, y + 0.3, need, color=colour)
        box(c, 11.35, y, 3.9, 0.85, [word], colour)
