"""T4, Chapter 10, fig:ole-lab-count-the-atoms. The 17 cards to copy, and two sheets with the old way to ethylene oxide, sorted."""

from _t4_10 import ASH, CHLOR, FULL, GONE, GOOD, GREY, OXY, figure, page, says, tint, words

H = 3.5
MASS = {"C": 12, "H": 1, "O": 16, "Cl": 35.5, "Ca": 40}
INK = {"C": ASH, "H": GREY, "O": OXY, "Cl": CHLOR, "Ca": GONE}
CARDS = ["C"] * 4 + ["O"] * 2 + ["Cl"] * 2 + ["Ca"] + ["H"] * 8
PRODUCT, REST = ["C", "C", "O", "H", "H", "H", "H"], ["Cl", "Cl", "Ca", "O", "H", "H"]
assert len(CARDS) == 17 and sum(MASS[a] for a in PRODUCT) == 44 and sum(MASS[a] for a in REST) == 129


def card(c, x, y, a, w=1.05, h=1.15):
    c.rounded_rect(x, y, x + w, y + h, 0.08, fill=tint(INK[a], 0.88), color=INK[a], width=1.1)
    words(c, x + w / 2, y + 0.72 * h, a)
    words(c, x + w / 2, y + 0.28 * h, str(MASS[a]), colour=INK[a])


@figure("t4-10-lab-count-the-atoms", size=(FULL, H), kind="drawing",
        alt="Seventeen cards: four carbon with 12, two oxygen with 16, two chlorine with 35.5, one calcium with 40 and eight hydrogen with 1. Below two sheets. On the "
            "sheet product lie two carbon, one oxygen and four hydrogen, together 44. On the sheet rest lie two chlorine, one calcium, one oxygen and two "
            "hydrogen, together 129.")
def views(c):
    page(c, FULL, H)
    for k, a in enumerate(CARDS):
        row, col = divmod(k, 9)
        card(c, 0.75 + 1.35 * col + (0.6 if row else 0), 7.55 - 1.35 * row, a)
    for x, w, name, some in ((0.2, 6.35, "product: 44", PRODUCT), (6.85, 6.35, "rest: 129", REST)):
        c.rounded_rect(x, 0.95, x + w, 5.75, 0.1, fill="#ffffff", color="ink", width=1.0)
        words(c, x + w / 2, 5.35, name, colour=GOOD if some is PRODUCT else GONE)
        for k, a in enumerate(some):
            row, col = divmod(k, 3) if len(some) == 6 else ((0, k) if k < 3 else (1, k - 3))
            n = (3, 4)[row] if len(some) == 7 else 3
            card(c, x + w / 2 - (1.35 * n - 0.3) / 2 + 1.35 * col, 3.45 - 1.6 * row, a)
    says(c, 13.2, 0.45, "counted")
