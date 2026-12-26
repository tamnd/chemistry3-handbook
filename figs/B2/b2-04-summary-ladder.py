"""B2, Chapter 4, fig:nad-summary. A ladder, a tray, a hop and a ratio."""

from _b2_04 import ELECTRON, IRON, bend, card, electron, lines, page, pair, ring, say, tray
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-04-summary-ladder", size=(FULL, H), kind="drawing",
        alt="Four small panels. A ladder with a blue arrow that falls from rung to rung. A ring that takes a hydrogen with two dots. A row of three "
            "diamonds with one dot that hops. Two crowds of round trays: one mostly empty, NAD plus, one mostly full, NADPH.")
def draw(c):
    page(c, FULL, H)
    for k, t in enumerate(("a ladder", "a tray", "a hop", "a ratio")):
        card(c, 0.1 + 3.35 * k, 0.75, 3.25 + 3.35 * k, 5.9)
        say(c, 1.68 + 3.35 * k, 0.35, t)
    for j, y in enumerate((5.0, 3.9, 2.8, 1.7)):
        c.segment((0.7, y), (2.2, y), color=ELECTRON, width=2.2)
        if j < 3:
            bend(c, (2.3, y), (2.3, y - 1.0), 0.28, ELECTRON, 1.2)
    ring(c, 4.75, 2.5, 0.75, full=True)
    c.segment((4.75, 3.25), (4.75, 3.85), width=1.2)
    c.circle((4.75, 4.1), 0.27, fill="white", width=1.1)
    say(c, 4.75, 4.1, "H")
    pair(c, (4.75, 3.25), (4.75, 3.85), 0.5, 0.26)
    say(c, 5.05, 5.1, "one H, both", color=ELECTRON)
    say(c, 5.05, 1.25, "2 electrons", color=ELECTRON)
    for j, (x, y) in enumerate(((7.4, 4.4), (8.4, 3.4), (9.4, 2.4))):
        c.polygon([(x + 0.36 * u, y + 0.36 * v) for u, v in ((0, 1), (1, 0), (0, -1), (-1, 0))], fill="#FFEDD5", color=IRON, width=1.3)
        if j:
            bend(c, (x - 0.75, y + 1.2), (x - 0.05, y + 0.45), 0.25, ELECTRON, 1.1)
    electron(c, 8.4, 3.4)
    lines(c, 7.75, 1.9, ("14 Å", "at most"), color="mutedtext")
    for base, name, full in ((3.55, r"$\mathrm{NAD^+}$", {4}), (1.45, "NADPH", {0, 1, 2, 4, 5})):
        for j in range(6):
            tray(c, 10.85 + 0.8 * (j % 3), base + 1.15 + 0.62 * (j // 3) - 0.35, j in full, False, 0.24, "")
        say(c, 11.65, base + 0.25, name)
