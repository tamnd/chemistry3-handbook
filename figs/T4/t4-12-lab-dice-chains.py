"""T4, Chapter 12, Section 7. The rule of the game and three chains."""

from _t4_12 import FULL, GREY, PETROL, WRONG, figure, page, panel, rect, tint, words

H = 2.1
DOTS = {1: ((0, 0),), 2: ((-1, 1), (1, -1)), 3: ((-1, 1), (0, 0), (1, -1)), 4: ((-1, 1), (1, 1), (-1, -1), (1, -1)), 5: ((-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)),
        6: ((-1, 1), (-1, 0), (-1, -1), (1, 1), (1, 0), (1, -1))}
CHAINS = ((6,), (3, 6), (1, 4, 2, 5, 6))


def die(c, x, y, n, r=0.21):
    ink = WRONG if n == 6 else "ink"
    c.rounded_rect(x - r, y - r, x + r, y + r, 0.06, color=ink, width=1.1, fill="#ffffff")
    for u, v in DOTS[n]:
        c.circle((x + 0.55 * r * u, y + 0.55 * r * v), 0.035, color=ink, width=0, fill=ink)


@figure("t4-12-lab-dice-chains", size=(FULL, H), kind="drawing",
        alt="Left the rule: a die with 1 to 5 gives one more square, a die with 6 means stop. Right three rows. The throw 6 gives a chain of one square. The throws 3, 6 give a chain of two squares. The throws 1, 4, 2, 5, 6 give a chain of five squares.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.9, 5.2, "the rule", GREY)
    for k in range(5):
        die(c, 0.55 + 0.52 * k, 3.55, k + 1)
    words(c, 0.35, 2.95, "one more square", pos="right")
    rect(c, 3.65, 3.3, 4.15, 3.8, colour=PETROL, fill=tint(PETROL, 0.5), width=1.1)
    words(c, 3.4, 3.55, "+")
    die(c, 0.55, 1.75, 6)
    words(c, 0.95, 1.75, "stop, the chain leaves", pos="right", colour=WRONG)
    words(c, 0.35, 0.8, ["each chain begins", "with one square"], pos="right", colour="mutedtext")
    words(c, 6.55, 4.85, "the throws")
    words(c, 9.9, 4.85, "the chain")
    words(c, 12.6, 4.85, "length")
    for k, chain in enumerate(CHAINS):
        y = 3.85 - 1.3 * k
        for i, n in enumerate(chain):
            die(c, 5.6 + 0.52 * i, y, n)
        for i in range(len(chain)):
            rect(c, 8.7 + 0.5 * i, y - 0.25, 9.2 + 0.5 * i, y + 0.25, colour=PETROL, fill=tint(PETROL, 0.5), width=1.1)
        words(c, 12.6, y, str(len(chain)))
