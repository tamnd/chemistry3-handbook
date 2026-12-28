"""M3, Chapter 5, fig:idx-no-map. Five questions about a pole that no map answers, each with a small picture."""

from _propmap import FULL, METAL, WOOD, WRONG, card, figure, page, say, tint


@figure("m3-05-what-no-map-shows", size=(FULL, 2.3), kind="drawing",
        alt="Five cards. How do two pieces hold together: two rods with a space between them. Who can mend it: a broken rod with a ring round it. Can I get it: an empty box. What do people know: a wooden lodge. How does it feel: a hand round a pole.")
def cards(c):
    page(c, FULL, 2.3)
    names = (("How do I", "join it?"), ("Who can", "mend it?"), ("Can I", "get it?"), ("What do", "people know?"), ("How does", "it feel?"))
    for k, w in enumerate(names):
        x = 0.2 + 2.64 * k
        card(c, x, 0.3, x + 2.5, 5.5, r=0.12)
        say(c, x + 1.25, 1.35, *w)
    ink = {"color": METAL, "width": 1.0, "fill": tint(METAL, 0.55)}
    c.rounded_rect(0.45, 3.3, 1.3, 3.6, 0.04, **ink)
    c.rounded_rect(1.6, 3.3, 2.45, 3.6, 0.04, **ink)
    say(c, 1.45, 4.3, "?", color=WRONG)
    x = 2.84
    c.polygon([(x + 0.25, 3.3), (x + 1.2, 3.3), (x + 1.35, 3.45), (x + 1.2, 3.6), (x + 0.25, 3.6)], **ink)
    c.polygon([(x + 2.25, 3.3), (x + 1.25, 3.3), (x + 1.4, 3.45), (x + 1.25, 3.6), (x + 2.25, 3.6)], **ink)
    c.rounded_rect(x + 0.9, 3.15, x + 1.65, 3.75, 0.08, color=WRONG, width=1.6)
    x = 5.48
    c.polygon([(x + 0.55, 2.85), (x + 1.95, 2.85), (x + 1.95, 3.95), (x + 0.55, 3.95)], color="ink", width=1.0, fill="white")
    c.polygon([(x + 0.55, 3.95), (x + 0.3, 4.5), (x + 1.0, 4.35), (x + 1.25, 3.95)], color="ink", width=1.0, fill="white")
    c.polygon([(x + 1.95, 3.95), (x + 2.2, 4.5), (x + 1.5, 4.35), (x + 1.25, 3.95)], color="ink", width=1.0, fill="white")
    x = 8.12 + 1.25
    c.polygon([(x - 0.85, 2.6), (x + 0.85, 2.6), (x, 4.6)], color=WOOD, width=1.2, fill=tint(WOOD, 0.85))
    for s in (-1, 1):
        c.segment((x - 0.85 * s, 2.6), (x + 0.2 * s, 5.05), color=WOOD, width=2.2)
    c.polygon([(x - 0.22, 2.6), (x + 0.22, 2.6), (x, 3.5)], color=WOOD, width=1.0, fill="white")
    x = 10.76 + 1.25
    c.rounded_rect(x - 0.22, 2.4, x + 0.22, 5.1, 0.05, color=WOOD, width=1.0, fill=tint(WOOD, 0.6))
    for j in range(4):
        y = 4.3 - 0.38 * j
        c.rounded_rect(x - 0.45, y - 0.17, x + 0.45, y + 0.17, 0.16, color="ink", width=1.0, fill="white")
    c.path([(x - 0.45, 4.35), (x - 0.75, 4.1), (x - 0.75, 3.2), (x - 0.45, 3.0)], color="ink", width=1.0)
