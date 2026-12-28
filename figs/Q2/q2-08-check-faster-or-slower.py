"""Q2, Chapter 8, fig:sur-check-faster-or-slower. Three reactions with the clouds of charge at the start and at the pass."""
from _q2_08 import FULL, INK, MINUS, PLUS, card, figure, lines, math, page, tint


def blob(c, x, y, a, b, sign, k):
    """A rounded cloud with half axes a and b. k is how pale it is (a pale one above 0.83 has no letter in the middle), and sign is "+", "-" or ""."""
    col = {"+": PLUS, "-": MINUS, "": "#6B7280"}[sign[-1:]]
    c.polygon([(x + a * math.cos(t / 30 * math.pi), y + b * math.sin(t / 30 * math.pi)) for t in range(60)], color=col, fill=tint(col, k) if sign else "white", width=0.9)
    if sign and k < 0.83:
        c.text((x, y), {"+": "$+$", "-": "$-$", "d+": r"$\delta+$", "d-": r"$\delta-$"}[sign], pos="center", gap=0, halo=False)


@figure("q2-08-check-faster-or-slower", size=(FULL, 3.0), kind="drawing",
        alt="Three rows, each with a start and a pass. 1: one neutral molecule; at the pass its two halves have a small plus and a small minus. 2: a small ball with a minus and a neutral molecule; at the pass one long pale cloud with a small minus at each end. 3: a ball with a plus and a ball with a minus, apart; at the pass they touch and both have become pale.")
def chart(c):
    page(c, FULL, 3.0)
    lines(c, 3.7, 7.2, "start", color="muted")
    lines(c, 9.9, 7.2, "pass", color="muted")
    for i in range(3):
        y = 5.75 - 2.25 * i
        card(c, 0.1, y - 1.0, 13.35, y + 1.0)
        lines(c, 0.5, y, str(i + 1), color="muted")
        c.arrow((6.1, y), (7.3, y), color=INK, width=1.4)
    y = 5.75
    blob(c, 3.3, y, 0.55, 0.5, "", 0)
    blob(c, 4.1, y, 0.55, 0.5, "", 0)
    blob(c, 9.2, y, 0.6, 0.5, "d+", 0.75)
    blob(c, 10.7, y, 0.6, 0.5, "d-", 0.75)
    y -= 2.25
    blob(c, 2.1, y, 0.5, 0.5, "-", 0.45)
    blob(c, 4.5, y, 1.1, 0.5, "", 0)
    blob(c, 9.95, y, 2.0, 0.55, "-", 0.85)
    for x in (8.5, 11.4):
        c.text((x, y), r"$\delta-$", pos="center", gap=0, halo=False)
    y -= 2.25
    blob(c, 2.1, y, 0.5, 0.5, "+", 0.45)
    blob(c, 5.0, y, 0.5, 0.5, "-", 0.45)
    blob(c, 9.4, y, 0.55, 0.5, "d+", 0.8)
    blob(c, 10.5, y, 0.55, 0.5, "d-", 0.8)
