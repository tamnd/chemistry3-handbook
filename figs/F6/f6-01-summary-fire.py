"""F6, Chapter 1, fig:fcm-summary. The way from the stone to the metal, with the people and with what each step leaves behind."""

from _f6_01 import BLACK, COPPER, FIRE, FULL, GREEN, GREY, SOURCE, STONE, card, figure, flames, lump, page, say, tint

STEPS = (("dig", "miners", "holes, tools"), ("sort and wash", "women, boys, men", "grey stone"), ("burn", "people at the furnace", "slag, charcoal"), ("use", "nearly everybody", "almost nothing"))


@figure("f6-01-summary-fire", size=(FULL, 2.8), aspect="auto", kind="story",
        alt="Four steps from left to right: dig, sort and wash, burn, use. Under each stands who did it: miners; women, boys and men; people at the furnace; nearly everybody. In the lowest row stands what is left "
            "behind: holes and tools; grey stone; slag and charcoal; almost nothing.")
def fire(c):
    page(c, FULL, 2.8)
    for k, (step, who, rest) in enumerate(STEPS):
        x = 1.65 + 3.39 * k
        card(c, x - 1.5, 4.1, x + 1.5, 6.95, GREY, 0.97)
        say(c, x, 6.6, rf"\textbf{{{step}}}")
        say(c, x, 3.45, who)
        card(c, x - 1.5, 0.75, x + 1.5, 1.75, SOURCE, 0.9)
        say(c, x, 1.25, rest, color=SOURCE)
        c.arrow((x, 3.05), (x, 1.9), color=GREY, width=1.2)
        if k:
            c.arrow((x - 1.86, 5.35), (x - 1.54, 5.35), color="ink", width=1.6)
    x = 1.65
    for u, v, r, g in ((-0.6, 4.75, 0.42, 0), (0.45, 4.8, 0.48, 1), (-0.1, 5.45, 0.42, 1), (0.75, 5.55, 0.3, 0)):
        lump(c, x + u, v, r, GREEN if g else STONE, seed=int(100 * r) + g, k=0.2 if g else 0.4)
    x += 3.39
    for k in range(9):
        lump(c, x - 0.85 + 0.42 * (k % 3), 4.75 + 0.42 * (k // 3), 0.2, GREEN, seed=k, k=0.2)
    for k in range(6):
        lump(c, x + 0.55 + 0.42 * (k % 2), 4.75 + 0.42 * (k // 2), 0.2, STONE, seed=k + 20, k=0.45)
    c.segment((x + 0.27, 4.5), (x + 0.27, 6.0), color=GREY, width=1.0, dash="dashed")
    x += 3.39
    c.polygon([(x - 0.9, 4.45), (x + 0.9, 4.45), (x + 0.65, 5.6), (x - 0.65, 5.6)], color="#B9785A", fill=tint("#B9785A", 0.5), width=1.1)
    flames(c, x - 0.55, x + 0.55, 5.6, h=0.6, n=3)
    c.polygon([(x - 0.55, 4.6), (x + 0.55, 4.6), (x + 0.5, 4.85), (x - 0.5, 4.85)], color=COPPER, fill=tint(COPPER, 0.3), width=0.8)
    c.polygon([(x - 0.5, 4.85), (x + 0.5, 4.85), (x + 0.46, 5.12), (x - 0.46, 5.12)], color=BLACK, fill=tint(BLACK, 0.4), width=0.8)
    x += 3.39
    c.polygon([(x - 1.05, 5.1), (x + 0.3, 5.1), (x + 0.3, 5.45), (x - 0.65, 5.45)], color=COPPER, fill=tint(COPPER, 0.3), width=1.0)
    c.rounded_rect(x + 0.3, 5.07, x + 1.1, 5.35, 0.06, color="#7C5A3A", fill=tint("#7C5A3A", 0.4), width=1.0)
    say(c, 6.73, 0.3, "what is left behind, and what we can read", color=GREY)
