"""S2, Chapter 11, fig:jrn-lab-game-steps. One round of the game in four pictures."""

from _s2 import TABLE, Art, _s1, drop, page, person, strip
from _s2_11 import play_card, sheet, way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-lab-game-steps", size=(FULL, 2.4), kind="drawing",
        alt="Four pictures of one round. One: a pile of cards with their faces down, and beside it a card with the word evaporate. Two: four drops go "
            "along an arrow from the sheet with the word sea to the sheet with the word air. Three: one drop goes from the sheet with the word river to "
            "the sheet with the word sea. Four: Mai counts all the drops with her finger, and the hand of a grown-up helps her from the side.")
def lab_game_steps(c):
    page(c, FULL, 2.4)
    def behind(k, b):
        if k == 3:
            hold.append(person(c, "mai", ((b[0] + b[2]) / 2, b[1] + 0.95), 0.6, left=(-1.5, 2.2), right=None, look=(0.3, -1.0), legs=False))


    hold = []
    bs = strip(c, 4, FULL, 2.4, behind=behind, top=None)
    for k, b in enumerate(bs):
        x, y = (b[0] + b[2]) / 2, b[1]
        if k == 3:
            continue
        Art(c).shape([(b[0] + 0.12, y + 0.35), (b[2] - 0.12, y + 0.35), (b[2] - 0.12, y + 4.75), (b[0] + 0.12, y + 4.75)], TABLE, None)
    x, y = (bs[0][0] + bs[0][2]) / 2, bs[0][1]
    for d in (0.16, 0.08, 0.0):
        play_card(Art(c, (x + d, y + 3.7 - d), 1.0), "", 0.95, 1.4)
    play_card(Art(c, (x, y + 1.45), 1.0), "evaporate", 1.42, 1.2)
    for k, (one, two, n) in ((1, ("air", "sea", 4)), (2, ("sea", "river", 1))):
        x, y = (bs[k][0] + bs[k][2]) / 2, bs[k][1]
        sheet(c, (x, y + 3.95), 2.3, 1.35, one)
        sheet(c, (x, y + 1.15), 2.3, 1.35, two)
        way(c, [(x + 0.9, y + 1.95), (x + 0.9, y + 3.15)], head=0.18)
        for j in range(n):
            drop(Art(c), (x - 0.75 + 0.42 * j if n > 1 else x + 0.3, y + 2.4), 0.19, "#8CC8E8", "#1F557D")
    b = bs[3]
    x, y = (b[0] + b[2]) / 2, b[1]
    Art(c).shape([(b[0] + 0.12, y + 0.35), (b[2] - 0.12, y + 0.35), (b[2] - 0.12, y + 2.35), (b[0] + 0.12, y + 2.35)], TABLE, None)
    sheet(c, (x, y + 1.3), 2.6, 1.6, "sea")
    for j in range(8):
        drop(Art(c), (x - 0.95 + 0.6 * (j % 4) + 0.12 * (j // 4), y + 1.78 - 0.4 * (j // 4)), 0.16, "#8CC8E8", "#1F557D")
    p = hold[0]
    _s1._arm(p, "mai", (0.72, 3.62), ((x + 0.35 - p.at[0]) / p.s, (y + 2.0 - p.at[1]) / p.s), 1)
    g = Art(c, (b[2] - 0.19, y + 0.6), 0.66)
    _s1._arm(g, "grandfather", (0.0, 0.0), (-0.85, 0.6), 1)
