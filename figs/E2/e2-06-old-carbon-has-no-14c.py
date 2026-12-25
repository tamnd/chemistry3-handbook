"""E2, Chapter 6: what a sack of old carbon does to the oxygen, to carbon-13 and to carbon-14 in the air."""

from _e2_06 import FINE, FULL, HEAT, INK, YELLOW, card, figure, page, tint, words

H = 3.1
def dots(c, x, y, n, marks, color):
    for k in range(n):
        u, v = x + 0.42 * (k % 6), y - 0.42 * (k // 6)
        kind = marks.get(k)
        c.circle((u, v), 0.15, color=INK, fill=color if kind is None else "white" if kind == 13 else YELLOW, width=0.8)
        if kind:
            c.text((u, v), str(kind), size="tiny", gap=0, pos="center")


@figure("e2-06-old-carbon-has-no-14c", size=(FULL, H), kind="particles",
        alt="Two cards of air, before and after. Between them stands a black sack with the words old carbon. Before: 12 pairs of oxygen, and carbon dioxide with two ringed carbon-13 and one starred carbon-14. After: fewer pairs of oxygen and more carbon dioxide, with the same ringed and starred ones among them. Under the cards three lines name what gets less.")
def draw(c):
    page(c, FULL, H)
    for x, name, ox, co in ((0.2, "before", 24, 12), (9.0, "after", 18, 18)):
        card(c, x, 2.2, x + 4.25, 7.2)
        words(c, x + 2.12, 7.55, name)
        words(c, x + 0.3, 6.8, "oxygen O₂", "#B91C1C", pos="right", size=FINE)
        dots(c, x + 0.6, 6.3, ox, {}, tint("#B91C1C", 0.2))
        words(c, x + 0.3, 4.25, "carbon of CO₂", INK, pos="right", size=FINE)
        dots(c, x + 0.6, 3.75, co, {2: 13, 7: 13, 9: 14}, "#6B7280")
    c.path([(5.7, 3.4), (5.5, 4.3), (5.85, 5.3), (6.3, 5.6), (7.1, 5.6), (7.55, 5.3), (7.9, 4.3), (7.7, 3.4)], closed=True, smooth=True, fill="#374151", color=INK, width=1.0)
    words(c, 6.7, 4.7, "old", "white")
    words(c, 6.7, 4.25, "carbon", "white")
    words(c, 6.7, 6.6, "burns")
    c.arrow((4.65, 6.15), (8.8, 6.15), width=1.6)
    words(c, 6.7, 2.95, "no 14, few 13", size=FINE)
    for x, a, b in ((2.2, "oxygen", "24 → 18"), (6.7, "share of carbon-13", "2 of 12 → 2 of 18"), (11.2, "share of carbon-14", "1 of 12 → 1 of 18")):
        words(c, x, 1.45, a)
        words(c, x, 0.9, b)
        words(c, x, 0.35, "less", HEAT)
