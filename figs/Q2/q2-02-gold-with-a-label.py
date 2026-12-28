"""Q2, Chapter 2, fig:lev-gold. The words that belong on the label of the gold standard."""
from _q2_02 import BACK, FULL, INK, STRUT, WAVE, card, figure, lines, np, page, tint

GOLD = "#B45309"


@figure("q2-02-gold-with-a-label", size=(FULL * 0.95, 2.3), kind="drawing",
        alt="A bar of gold with the name CCSD(T) on it. A label hangs on it by a string and says: good for one leading determinant, with a large set, for a small molecule. Under it stands: not for stretched bonds.")
def gold(c):
    page(c, FULL * 0.95, 2.3)
    c.polygon([(0.4, 1.4), (5.4, 1.4), (4.8, 3.2), (1.0, 3.2)], color=GOLD, fill=tint(GOLD, 0.7), width=1.2, layer=BACK)
    c.polygon([(1.0, 3.2), (4.8, 3.2), (5.4, 3.75), (1.6, 3.75)], color=GOLD, fill=tint(GOLD, 0.85), width=1.2, layer=BACK)
    c.polygon([(5.4, 1.4), (6.0, 2.0), (5.4, 3.75), (4.8, 3.2)], color=GOLD, fill=tint(GOLD, 0.55), width=1.2, layer=BACK)
    c.text((2.9, 2.25), STRUT + "CCSD(T)", size="large", color=INK)
    p = np.array([(5.1, 3.45), (5.6, 5.0), (6.9, 4.9), (7.17, 3.28)])
    t = np.linspace(0, 1, 40)[:, None]
    c.curve((1 - t) ** 3 * p[0] + 3 * t * (1 - t) ** 2 * p[1] + 3 * t * t * (1 - t) * p[2] + t ** 3 * p[3], color="muted", width=0.9)
    card(c, 7.0, 0.7, 12.6, 5.0, color=INK, width=1.1)
    c.circle((7.25, 3.2), 0.09, color="muted", fill="white")
    c.text((7.6, 4.5), STRUT + "good for", pos="right", gap=0, color="muted")
    lines(c, 7.6, 3.85, "one leading determinant", "a large set", "a small molecule", step=0.62, pos="right")
    c.text((7.6, 1.3), STRUT + "not for a stretched bond", pos="right", gap=0, color=WAVE)
